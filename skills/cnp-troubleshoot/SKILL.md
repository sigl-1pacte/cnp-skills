---
name: cnp-troubleshoot
description: Diagnose what is wrong with a project or team on CNP, 1pacte's platform, with the cnp CLI, changing nothing until the cause is known. Failed or stuck operations, a release that never came, a failed pipeline or cnp-config.yaml, an environment blocked, degraded, down or unknown, a missing secret, a failed migration, refused commands (Forbidden, 409, 422), the configuration in force, logs and metrics in Grafana, and who changed what in the audit. Use when the user says something on CNP failed, is broken, blocked, down, slow or refused, or asks who did something.
---

# Troubleshoot on CNP

Diagnose first, change nothing: every command in the first sections only reads. Find the cause, then propose the fix and the command, and run a write only after the user's yes.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. Use `-o json` to read the answers.

## Start broad

```sh
cnp team overview                               # packages, use, projects and environments, operations under way
cnp project show <project>                      # its environments, their state and release reached
cnp environment show <project> [prod|staging]   # release declared and reached, state, deployments
cnp operation list --project <project> --status failed
```

## Read the state of an environment

| State | Cause | Next |
|---|---|---|
| `healthy` | the release runs and answers | — |
| `deploying` | a deployment in progress | `cnp release watch <project>` |
| `blocked` | a declared secret has no value, or a database it needs was deleted | `cnp secret list <project> [--env …]`; then see *Fix* below |
| `degraded` | some pods do not answer | logs and restarts in Grafana (below) |
| `down` | no pod answers | logs; `cnp project config <project> --env prod` for the command, port and health in force |
| `empty` | nothing deployed yet | is there a release? `cnp release list <project>` |
| `unknown` | no reading for two minutes | wait a minute and read again |

When the release *declared* differs from the one *reached*, a deployment is running or failed: its operation is in `cnp operation list`.

## A failed operation

```sh
cnp operation show <id>     # kind, target, author, attempts, step reached, error, and each step
```

The operation stopped at the failed step, whose error says why; nothing is retried by itself. For several failures, group them by cause (step and error) and explain each in one sentence with what must change first. Once the cause is fixed and the user agrees:

```sh
cnp operation retry <id>    # resumes from the step reached
```

A write made after a failure supersedes the failed operation, which can no longer be retried.

## A release that did not come

| Symptom | Cause |
|---|---|
| `cnp release watch` ends with `no release` | the merge into `main` held only non-releasing commits (`chore`, `docs`…), or `cnp-config.yaml` is `version: 1` |
| `no release started within 10 minutes` | nothing reached `main`, or the pipeline failed before the release |
| the job `cnp-config` failed | an invalid `cnp-config.yaml`: each line `cnp-config.yaml: <path>: <message>` names the field |
| the job `cnp-commits` failed | a commit message breaks Conventional Commits; it names the commit |
| the job `cnp-databases` failed | a migration already on the target branch was changed or removed |
| no image for a service (`cnp project images <project>`) | the change is not on `main` yet, or its build failed |
| the release is refused on a host name | `<service>-<project>-<team>[-staging]` is over 58 characters, or taken |
| a deployment failed at `migrations` | the file and the message are in the step; the previous pods still serve |

The pipeline's jobs are in the repository's GitLab pipelines; `cnp project links <project>` gives the repository's address.

## A refused command

| Answer | Meaning |
|---|---|
| exit 2, `not signed in` | `cnp login` (see `cnp-cli`) |
| exit 2, `no current team` | pass `--team <team>` |
| exit 2, `error: <field>: <message>` | an invalid argument; nothing was sent |
| `Forbidden` | the user's role or level does not allow it: say which is needed, and who has it |
| `409` | one operation at a time (it names the one in progress: watch it), the team or project is not ready, a name is taken, or `prod` refuses a release `staging` never reached |
| `422` | an invalid request, such as a template that does not fit the type |

## Logs, metrics, configuration

The CLI does not print logs. They are in the team Grafana, `https://team-grafana.cnp.1pacte.tech`: the dashboard **Environment** (state, readiness, CPU, memory, restarts of each service) and **Logs** (newest first, filter by service and text; kept at most 7 days). Give the user the link; `cnp project links <project> [--env prod]` lists the ones they may open (repository, Grafana, Argo CD read-only, OpenBao). A value that could not be measured is `unknown`, never `0`.

```sh
cnp project config <project> --env prod   # the configuration prod runs, with a warning if it differs from the latest release
```

## Who did what

```sh
cnp audit list --project <project> --limit 500 -o json   # from viewer
cnp audit list --team <team> --limit 500 -o json         # managers
```

Each event has its time, author, agent, action, target and result; a write that started an operation shows its outcome (`accepted → failed`) and its `operation_id`. Answer the question first, then list the events it rests on. If 500 events do not reach back far enough, say so.

## Fix, after the user's yes

| Cause | Fix | Skill |
|---|---|---|
| a `missing` secret | the user runs `cnp secret set <project> <NAME> [--env …]`, then retry or redeploy | `cnp-deploy` |
| a bad release in `prod` | roll back: `cnp release deploy <project> v<previous>` | `cnp-deploy` |
| an invalid `cnp-config.yaml` | fix the field, check it locally, push | `cnp-projects` |
| a failing migration | a new migration in a new release | `cnp-databases` |
| a transient failure of a step | `cnp operation retry <id>` | — |

## Report

End with: what is wrong, the cause and the evidence (state, step, error, event), the fix with the exact command, and whether you ran it. Never print a token or a secret value.

## Common mistakes

| Mistake | Fix |
|---|---|
| Retrying before knowing the cause | Read `cnp operation show <id>` first |
| Redeploying to "see if it helps" | Diagnose; a redeploy is a write in `prod` |
| Reading `unknown` as zero | It means no reading; wait and read again |
| Retrying a `409` | Watch the operation it names |
