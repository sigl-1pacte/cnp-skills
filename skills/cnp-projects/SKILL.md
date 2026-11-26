---
name: cnp-projects
description: Set up and organise work on CNP, 1pacte's platform, with the cnp CLI. Create a project (empty or with a first service from a template) on the private cloud, OVH or Azure, add a service from a template, choose a service type (web, private, worker), browse the catalogue, write cnp-config.yaml services (replicas, high availability with ha, observability), show a service, manage team and project members, levels and owners, change the team's compute, storage and AI packages on each cloud, and delete or restore a project. Use when the user asks to create, configure or organise a CNP project, service or team membership.
---

# Set up projects on CNP

A team holds projects; a project is a GitLab repository, its environments and its members. Its file `cnp-config.yaml` declares its services (one image each) and its pipeline. This skill creates and organises them.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. Read the user's role and levels in `cnp whoami`: most actions below need a manager of the team or a level on the project, and the platform refuses the others.

## Create a project

For a **manager** of the team. The team must be ready, else `409`.

```sh
cnp template list                       # if the user wants a first service
cnp project create <project> --owner <username> [--description "<text>"] [--cloud private|ovh|azure] [--team <team>]
cnp project create <project> --owner <username> --service <service> --template <template> --type <web|private|worker> [--with-database [--database <name>]] [--with-sign-in]
```

- **Name**: 2 to 20 characters, lowercase letters, digits and hyphens, starting with a letter, not ending with a hyphen. Reserved: `cnp`, `platform`, `admin`, `api`, `docs`, `default`, `kube`, `system`, and GitLab's words (`new`, `edit`, `raw`, `tree`…). A name that breaks a rule is refused before anything is created.
- `--owner` is required: any active member of the team, the user included. Ask whom when the user did not say.
- `--description`: at most 200 characters.
- Without `--service` the project starts empty and makes no release until it has a service. With it, `--template` and `--type` are required, and `--type` must be one the template fits (`cnp template list` shows them). `--with-database` takes the template's variant with a database (see `cnp-databases`); `--with-sign-in` declares a sign-in client for a `web` service (see `cnp-sign-in`).
- `--cloud`: where the project runs, `private` by default. See *Choose the cloud*; ask the user when they mention OVH, Azure or a public cloud.

The command prints `Project <project>: creating on <cloud> (operation <id>)` and follows its operation to `succeeded`. Then `cnp project show <project>` gives the repository's address and the environment `prod`. A first service builds its first image within a few minutes (`cnp project images <project>`), and releases `v0.1.0`: follow it with `cnp release watch <project>` (see `cnp-deploy`).

## Choose the cloud

A project runs on one cloud, chosen at creation and **never changed**: its environments, services and databases all run there.

| Cloud | Key | Differences |
|---|---|---|
| Private (GCP) | `private` | The default. Backups and restores, Argo CD link |
| OVH | `ovh` | Public cluster in Paris. No database backups or restores, no Argo CD link; its databases last as long as the OVH cluster, which is brought up when needed |
| Azure | `azure` | Public cluster in Denmark East. As OVH, and its platform runs on one node: `ha: true` covers the loss of a node or zone of the team's services, not of the platform's node (services keep running but are unreachable from outside until it is back); it has room for fewer replicas |

The team needs a compute and a storage package on that cloud first (see *Change a package*), else `422` with `the team <team> has no package on <cloud>: …`. When the user wants database backups, keep the project on `private`. Moving a project means creating a new one.

## Add a service from a template

For a **developer** of the project and above. CNP writes the service on a branch `cnp/add-service-<service>` and opens a merge request into `dev`; nothing reaches `dev` until someone merges it.

```sh
cnp service add <project> <service> --template <template> --type <web|private|worker> [--with-database [--database <name>]] [--with-sign-in] [--merge]
```

- `<service>`: 1 to 40 lowercase letters, digits and dashes, starting with a letter; not starting with `db-`.
- `--merge` merges the merge request once its pipeline passes. Pass it only when the user asks; without it, the merge request waits for a review.
- The command ends with the address of the merge request: give it to the user.
- `422`: the template does not exist, does not fit the type, or has no database variant. `409`: the service, its folder or the branch already exists (the answer gives the earlier merge request). Nothing is written when it is refused.

Before choosing, `cnp catalogue list` lists the services a project can use, and `cnp catalogue show <entry>` gives one's purpose, usage, configuration, quotas and cost (`cnp catalogue show postgresql`).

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
observability: true          # logs, metrics and health in the portal and Grafana
services:
  api:
    type: web
    command: [uvicorn, api.main:app, --host, 0.0.0.0, --port, "8000"]   # required for stack python
    port: 8000
    health: /health          # web and private: the readiness probe
    depends: [prices]        # services or databases that must be ready first
    replicas: 2              # 1 to 3
    ha: true                 # prod only: at least 2 replicas, in different zones
  prices:
    type: private
    stack: rust              # python (default), sveltekit, react or rust
    port: 8000
```

- `observability: true` is needed for logs, metrics and health: without it, the portal and Grafana say observability is not requested. Add it to every new project unless the user refuses.
- `ha: true` keeps a service answering through the loss of a node or a zone, in `prod` only (`staging` ignores it). `replicas: 1` becomes 2, and every replica counts in the team's packages: tell the user it doubles the service's reservation. A replica the packages cannot hold fails the deployment.

The key is the service's name and must match its folder and its package name. `command` is a list of arguments, none holding a comma or a double quote. Every field, with its rules: [references/configuration.md](references/configuration.md). Secrets, `staging` and the pipeline are in `cnp-deploy`; databases in `cnp-databases`.

Read what an environment runs for one service (type, replicas, the row *HA*):

```sh
cnp service show <project> <service> [--env staging]
```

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

A team has a compute and a storage package (S, M, L or XL) **on each cloud it uses**, and one AI package (none, S, M or L). A cloud's packages cap what the team's projects on that cloud reserve; the team is charged the sum of all of them each month, plus sign-in (0.002 € per successful sign-in) and observability (0.50 € per GiB of logs, 6 € per 1,000 metric series a month), which have no package and are charged by use. Every team has packages on `private`. Members read them; **managers** change them. Show the price before any change and get the user's yes.

```sh
cnp packages                                  # the catalogues and their prices
cnp team show                                 # the team's packages, charge, reserved and used, a recommendation per kind; Sign-in and Observability by use
cnp team package --compute L [--storage M]    # an upgrade applies at once (an operation)
cnp team package --compute S                  # a downgrade is scheduled for the 1st of next month
cnp team package --ai S
cnp team package --cancel compute|storage|ai  # cancel a scheduled change
cnp team package --compute M --cloud ovh      # add a cloud: the other kind takes the default (S), and the command says so
cnp team package --remove --cloud ovh         # remove a cloud and the team's space there
```

Without `--cloud`, the command acts on `private`. `--remove` is refused (`409`) while a project of the team is on that cloud, deleted projects not yet purged included; `private` cannot be removed. The AI package is one per team: `--ai` with a cloud other than `private` is refused (`422`). For the AI gateway itself, see `cnp-ai`.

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
| Creating a project on `ovh` before the team has packages there | `cnp team package --compute <package> --cloud ovh` first, with the manager's yes |
| Promising to move a project to another cloud | The cloud never changes: create a new project |
| Forgetting `observability: true` | Without it, no logs, metrics or health are shown |
| `ha: true` without warning about the cost | Tell the user each replica counts in the packages |
| Deleting a project to "start over" | It is purged after 24 hours; confirm with the user first |
