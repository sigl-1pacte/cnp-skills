---
name: cnp-projects
description: Set up and organise work on CNP, 1pacte's platform, with the cnp CLI. Create a project (empty or with a first service from a template), add a service from a template, choose a service type (web, private, worker), browse the catalogue, write cnp-config.yaml services, manage team and project members, levels and owners, change the team's compute, storage and AI packages, and delete or restore a project. Use when the user asks to create, configure or organise a CNP project, service or team membership.
---

# Set up projects on CNP

A team holds projects; a project is a GitLab repository, its environments and its members. Its file `cnp-config.yaml` declares its services (one image each) and its pipeline. This skill creates and organises them.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. Read the user's role and levels in `cnp whoami`: most actions below need a manager of the team or a level on the project, and the platform refuses the others.

## Create a project

For a **manager** of the team. The team must be ready, else `409`.

```sh
cnp template list                       # if the user wants a first service
cnp project create <project> --owner <username> [--description "<text>"] [--team <team>]
cnp project create <project> --owner <username> --service <service> --template <template> --type <web|private|worker> [--with-database [--database <name>]]
```

- **Name**: 2 to 20 characters, lowercase letters, digits and hyphens, starting with a letter, not ending with a hyphen. Reserved: `cnp`, `platform`, `admin`, `api`, `docs`, `default`, `kube`, `system`, and GitLab's words (`new`, `edit`, `raw`, `tree`…). A name that breaks a rule is refused before anything is created.
- `--owner` is required: any active member of the team, the user included. Ask whom when the user did not say.
- `--description`: at most 200 characters.
- Without `--service` the project starts empty and makes no release until it has a service. With it, `--template` and `--type` are required, and `--type` must be one the template fits (`cnp template list` shows them). `--with-database` takes the template's variant with a database (see `cnp-databases`).

The command follows its operation to `succeeded`. Then `cnp project show <project>` gives the repository's address and the environment `prod`. A first service builds its first image within a few minutes (`cnp project images <project>`), and releases `v0.1.0`: follow it with `cnp release watch <project>` (see `cnp-deploy`).

## Add a service from a template

For a **developer** of the project and above. CNP writes the service on a branch `cnp/add-service-<service>` and opens a merge request into `dev`; nothing reaches `dev` until someone merges it.

```sh
cnp service add <project> <service> --template <template> --type <web|private|worker> [--with-database [--database <name>]] [--merge]
```

- `<service>`: 1 to 40 lowercase letters, digits and dashes, starting with a letter; not starting with `db-`.
- `--merge` merges the merge request once its pipeline passes. Pass it only when the user asks; without it, the merge request waits for a review.
- The command ends with the address of the merge request: give it to the user.
- `422`: the template does not exist, does not fit the type, or has no database variant. `409`: the service, its folder or the branch already exists (the answer gives the earlier merge request). Nothing is written when it is refused.

To write a service by hand instead: a folder `services/<service>/`, a project of its stack's tool with its own lock file (`uv.lock`, `pnpm-lock.yaml` or `Cargo.lock`), and its declaration in `cnp-config.yaml`. Stacks: <https://docs.cnp.1pacte.tech/stacks/>.

## Choose the service type

| The service… | Type | `port` | Reached by |
|---|---|---|---|
| serves a site or an API to everyone | `web` | required | everyone, at its public URL |
| serves an API for the project's other services | `private` | required | the project's services, at `http://<service>:<port>` |
| processes a queue or loops in the background | `worker` | refused | no one |

A scheduled job (`cron`) does not exist yet. When unsure, prefer `private`: a `web` service is public.

## Write `cnp-config.yaml`

At the root of the repository, `version: 2`. A service:

```yaml
version: 2
services:
  api:
    type: web
    command: [uvicorn, api.main:app, --host, 0.0.0.0, --port, "8000"]   # required for stack python
    port: 8000
    health: /health          # web and private: the readiness probe
    depends: [prices]        # services or databases that must be ready first
    replicas: 1              # 1 to 3
  prices:
    type: private
    stack: rust              # python (default), sveltekit, react or rust
    port: 8000
```

The key is the service's name and must match its folder and its package name. `command` is a list of arguments, none holding a comma or a double quote. Every field, with its rules: [references/configuration.md](references/configuration.md). Secrets, `staging` and the pipeline are in `cnp-deploy`; databases in `cnp-databases`.

Before pushing, check the file with the command written in the repository's `README.md` and `AGENTS.md` (`uvx … cnp-ci@<version> check`); its version is the one the pipeline uses.

## Manage members

Every change is an operation (`--no-wait` accepted).

```sh
cnp team member list
cnp team member add <username>          # managers; a GitLab username, even before their first sign-in
cnp team member remove <username>       # managers

cnp project member list <project>
cnp project member add <project> <username> --level viewer|developer|maintainer
cnp project member set-level <project> <username> <level>
cnp project member remove <project> <username>
cnp project member set-owner <project> <username>   # managers; the previous owner becomes a maintainer
```

- Only an **active** member of the team gets a level: add the person to the team first, and wait for the operation. A team membership is `pending` until it succeeds; an unknown GitLab username fails it.
- The owner of the project or a manager of the team changes members and levels. A manager is named by a platform admin (`cnp admin team member set-role`), not by a manager.
- For several people, add each to the team, then each to their projects, follow each operation, and report one table: person, project, level, final status. If one fails, note its step and error and go on; retry nothing without asking.

## Change a package

A team has a compute and a storage package (S, M, L or XL) and an AI package (none, S, M or L). They cap what its projects reserve and set what the team is charged each month. Members read them; **managers** change them. Show the price before any change and get the user's yes.

```sh
cnp packages                                  # the catalogues and their prices
cnp team show                                 # the team's packages, charge, reserved and used, a recommendation per kind
cnp team package --compute L [--storage M]    # an upgrade applies at once (an operation)
cnp team package --compute S                  # a downgrade is scheduled for the 1st of next month
cnp team package --ai S
cnp team package --cancel compute|storage|ai  # cancel a scheduled change
```

A downgrade prints its date and warns when the projects reserve more than the smaller package: on the 1st it is cancelled if they still do. Lower the `resources` of the services first. With no option the command exits 2.

## Delete and restore a project

The owner or a manager deletes; a manager restores. Confirm with the user, naming the project, before deleting.

```sh
cnp project delete <project>
cnp project restore <project>       # within 24 hours
```

Access is removed at once and the repository archived. `cnp project show <project>` prints `Restorable until`. After 24 hours the project is **purged for good**: repository, groups and namespace. The name stays taken until then.

## Common mistakes

| Mistake | Fix |
|---|---|
| Giving a level to someone not yet in the team | `cnp team member add` first, and wait for its operation |
| `set-level` to change the owner | `set-owner`, by a manager |
| Choosing `web` for an internal API | `private`: `web` is public |
| `--merge` on `cnp service add` without being asked | Leave the merge request for review |
| A downgrade while the projects reserve more | Lower their `resources` first, or the downgrade is cancelled on the 1st |
| Deleting a project to "start over" | It is purged after 24 hours; confirm with the user first |
