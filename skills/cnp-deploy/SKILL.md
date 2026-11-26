---
name: cnp-deploy
description: Release and deploy a project on CNP, 1pacte's platform, with the cnp CLI. Write the commit messages that make a release, declare the pipeline in cnp-config.yaml, follow a release with cnp release watch, add staging and promote to prod, deploy by hand, roll back, set and apply secrets, and expose a web service and find its URL. Use when the user asks to ship, release, deploy, promote, roll back, redeploy, set a secret or get the URL of a CNP service.
---

# Release and deploy on CNP

Nobody tags by hand: a merge into `main` makes a release when its commits ask for one, and a release is deployed to the project's environments (`prod`, and `staging` when declared). This skill takes a change from a commit to its URL.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. Check the user's level on the project in `cnp whoami`: a **developer** pushes to `dev` and deploys `staging`; a **maintainer** merges into `main` and deploys `prod`.

## Make a release

1. Commit on a branch with [Conventional Commits](https://www.conventionalcommits.org/), one line each: `feat(api): add a greeting`, `fix: refuse an empty name`. Types: `feat`, `fix`, `perf`, `refactor`, `docs`, `test`, `build`, `ci`, `chore`, `style`, `revert`; `!` after the type or a `BREAKING CHANGE:` footer marks a breaking change.
2. Open a merge request into `dev`. Its job `cnp-commits` fails on a message that breaks the convention and names the commit: rewrite it (`git commit --amend`, or a rebase for an older one) and push again. Merges never squash, so every message counts.
3. A maintainer merges `dev` into `main`. The version follows from the commits of that merge:

| Commits in the merge into `main` | Next version |
|---|---|
| a breaking change | next major (next minor below 1.0.0) |
| a `feat` | next minor |
| a `fix` or `perf` | next patch |
| only other types | no release |

The first release is `v0.1.0`. A `cnp-config.yaml` of `version: 1` builds images but never releases: move it to `version: 2`.

## Follow it

```sh
cnp release watch <project>
```

It follows the build job by job, then the version and its changelog, then the deployment step by step, and ends with the URLs of the `web` services. Exit 0 when everything succeeded, 1 if not. It ends with:

- the URLs: deployed;
- `no release`: the merge released nothing (see the table above);
- `v<version> is ready; deploy it with cnp release deploy <project> v<version>`: the environment is `manual`, a maintainer deploys it;
- `v<version> is in staging; promote it with cnp release deploy <project> v<version>`: waiting for the promotion to `prod`;
- `no release started within 10 minutes`: nothing reached `main`, or the pipeline failed (see `cnp-troubleshoot`).

A deployment can also fail because a replica does not fit the team's packages on the project's cloud (more `replicas`, or `ha: true` in `prod`), or because the OVH cluster is down (`cluster ovh is not up`): see `cnp-troubleshoot`.

Then: `cnp release list <project>`, `cnp release show <project> <version>` (services, images, changelog), `cnp environment show <project> [prod|staging]` (the release declared and reached, the state, the deployments).

## Deploy, promote, roll back

One command does all three: it deploys a given release to an environment and follows it.

```sh
cnp release list <project>
cnp release deploy <project> v<version> [--env prod|staging] [--no-wait]
```

- **Deploy by hand** a release waiting in the mode `manual`.
- **Promote** to `prod` the release `staging` has. `prod` refuses (`409`) a release `staging` never reached, except a rollback to a release `prod` already ran.
- **Roll back** by deploying an older release. No migration runs backwards, and in the mode `auto` the next release deploys as usual.
- **Redeploy** the release that runs, to apply a new secret value.

`--env` is `prod` (default) or `staging`. Deploying to `prod` needs a maintainer: show the user the version and the environment, and get their yes first.

## Environments and modes

```yaml
environments:
  staging: {}            # declare staging; the first release that declares it creates it
  prod:
    deploy: auto         # auto or manual
```

Without `staging`, `prod` is `auto`: every release deploys at once. With `staging`, every release goes to `staging` first and `prod` is `manual` by default; `deploy: auto` on `prod` promotes once `staging` has the release, and only forward. `staging` has its own secrets, URL and namespace; its pods count in the team's package. Removing it from the file removes it at the next release, with its secret values and history.

## Secrets

Declare the name on the services that read it, as an environment variable:

```yaml
services:
  api:
    secrets: [STRIPE_KEY]   # uppercase letters, digits, underscores; at most 64; not PORT, PGSSLROOTCERT, NODE_EXTRA_CA_CERTS or CNP_*
```

**You never handle the value.** Do not ask for it in the conversation, never put it in an argument, a file or a commit. Ask the user to run, in their own terminal:

```sh
cnp secret set <project> STRIPE_KEY [--env staging]   # asks for the value without echoing it
```

(It also reads standard input, `< file`, for a value the user keeps in a file.) Then check, without any value shown:

```sh
cnp secret list <project> [--env staging]
```

| State | Meaning |
|---|---|
| `set` | declared, has a value |
| `missing` | declared, no value: the deployment is `blocked` |
| `unused` | has a value, no longer declared |

A new value reaches the pods at the next deployment: redeploy the release that runs, `cnp release deploy <project> v<version> [--env …]`. A blocked deployment: set the secret, then retry its operation (`cnp operation list --project <project> --status failed`, then `cnp operation retry <id>`) or redeploy.

## Expose a service

Only a `web` service has a public URL:

```text
prod:     https://<service>-<project>-<team>.apps.cnp.1pacte.tech
staging:  https://<service>-<project>-<team>-staging.apps.cnp.1pacte.tech
```

`cnp release watch` prints them at its end and `cnp environment show <project>` lists them. The same names hold on both clouds (`private` and `ovh`). The first label (`<service>-<project>-<team>[-staging]`) is at most 58 characters, else the release is refused: shorten a name. `health: /health` is the readiness probe; `preview: /docs` the page the portal shows. A `web` service is public: put no secret in its responses.

## The pipeline

Declared under `pipeline` in `cnp-config.yaml`; it runs on merge requests, pushes to `dev` and pushes to `main` only. A `.gitlab-ci.yml` has no effect, and images are built from `main` only.

```yaml
pipeline:
  jobs:
    api-tests:
      run: cd services/api && uv run --locked pytest   # a command, or a list of commands
      on: [merge_request, dev, main]
      image: python                                     # python (default), node or rust
  catalogue:
    security-scan:
      on: [merge_request, main]
```

`security-scan` runs Bandit on the Python code and Trivy on the locked dependencies, secrets and, on `main`, each image built; a finding only warns (the job turns orange, the pipeline goes on). Read the findings of the latest scan of `main` with `cnp project security <project>`.

At most 20 jobs. An invalid file fails the job `cnp-config`, one line per error: `cnp-config.yaml: <path>: <message>`. Every field: [references/configuration.md](references/configuration.md). Check locally with the command in the repository's `README.md` or `AGENTS.md`.

## Common mistakes

| Mistake | Fix |
|---|---|
| Tagging a version by hand | Let the commits decide; merge into `main` |
| A `chore:` merge expected to release | Only `feat`, `fix`, `perf` and breaking changes release |
| Asking the user for a secret value | They run `cnp secret set` themselves |
| Setting a secret and waiting for it to apply | Redeploy the release that runs |
| Promoting a release `staging` never reached | Deploy it to `staging` first |
| Expecting a rollback to undo migrations | It does not: migrations only go forward (see `cnp-databases`) |
| `--env dev` | Only `prod` and `staging` exist |
