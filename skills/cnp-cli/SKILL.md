---
name: cnp-cli
description: Use the cnp CLI of CNP, 1pacte's cloud-native platform. Install it, sign in, choose the team, read teams, projects, environments, releases and operations as JSON, follow and retry long actions, handle exit codes and refusals, and use personal tokens, within the safety rules for acting with the user's rights. Use whenever the user mentions cnp, CNP or the 1pacte platform, asks what they can access, or before any other cnp-* skill.
---

# Use the cnp CLI

`cnp` is the command line of CNP. It is a client of the platform API: it does what the user's rights allow and nothing more, so a refusal is the platform's answer, never something to work around. This skill is the base of the other `cnp-*` skills: get through *Before anything* first, then follow the skill of the task.

## Before anything

1. **Installed?** Run `cnp --help`. If the command is missing, install it with [uv](https://docs.astral.sh/uv/) (no GitLab account is needed):

   ```sh
   uv tool install cnp-cli --index cnp=https://gitlab.cri.epita.fr/api/v4/projects/32152/packages/pypi/simple
   ```

   `uv tool upgrade cnp-cli` upgrades it.
2. **Signed in?** Run `cnp whoami`. It prints the username, whether the user is a platform admin, each team with the user's role, each project with the user's level. Keep that answer: it tells you what the user may do.
   - Exit code 2 with `not signed in: run cnp login`: run `cnp login --no-browser`. It prints `Open <url> and check the code <code>`, then waits. Give the user the address and the code, and wait until they approve; it ends with `Signed in as <username>`. If you cannot see its output while it waits, ask the user to run `cnp login` in their own terminal.
   - Never run `cnp logout` unless asked.
3. **Which team?** A command acts on `--team <team>`, else `CNP_TEAM`, else the team stored by `cnp team use`. With none it exits 2 with `no current team: run cnp team use <team>`. List the teams with `cnp team list`. Prefer `--team <team>` on each command: `cnp team use` changes the user's stored setting for every later command, so run it only when the user asks.

## Read the state

Every command accepts `--output json` (`-o json`): stdout then holds JSON only, and human messages go to stderr. Use it whenever you parse an answer.

| To know | Run |
|---|---|
| Who the user is, their teams, roles, projects and levels | `cnp whoami` |
| The teams; one team with its packages, charge (sign-in and observability by use) and use | `cnp team list`, `cnp team show [<team>]` |
| A team at a glance: packages, use, projects, operations under way | `cnp team overview` |
| The projects of a team, with their cloud; one project with its cloud and environments | `cnp project list`, `cnp project show <project>` |
| One service as an environment runs it: type, replicas, high availability | `cnp service show <project> <service> [--env staging]` |
| The configuration in force; the links to the project's tools | `cnp project config <project> [--env prod]`, `cnp project links <project>` |
| The releases; one release with its services and changelog | `cnp release list <project>`, `cnp release show <project> <version>` |
| The environments; one with its deployments | `cnp environment list <project>`, `cnp environment show <project> [prod\|staging]` |
| The operations; one with its steps | `cnp operation list [--project <p>] [--status failed]`, `cnp operation show <id>` |
| Who did what | `cnp audit list [--project <p>] [--limit <n>]` |
| The services a project can use; one with its usage and cost; the templates of a service | `cnp catalogue list`, `cnp catalogue show <entry>`, `cnp template list` |
| What CNP's platform agent wrote in the team's morning digest (07:00, Europe/Paris) | `cnp team digest` |
| The packages and their prices | `cnp packages` |
| Whether the team's AI keys may reach non-EU models; what the team spent on AI | `cnp team ai [<team>]`, `cnp ai usage` |

Read before you write: check the target exists and what state it is in before you change it.

## Long actions: operations

A command that writes (create a project, add a member, deploy…) starts an **operation**. The command prints its id, then one line per step (`HH:MM:SS  <step>  <status>  <error>`), then the final status, and exits 0 if it `succeeded`, 1 if it `failed`. With `-o json` it writes one JSON object per line. With `--no-wait` it returns as soon as the action is accepted, printing only the id.

- `cnp operation watch <id>`: follow an operation started earlier. Stopping the watch does not stop the operation.
- `cnp operation retry <id>`: resume a failed operation from the step it reached, once its cause is fixed. Retry only after the user agrees, never in a loop.
- **One operation at a time** per team or project: a second write is refused with `409` and names the operation in progress. Watch that one to its end, then try again. A write after a failed operation supersedes it, which can then no longer be retried.

When an operation fails, follow the `cnp-troubleshoot` skill.

## Exit codes and refusals

| Exit | Meaning | What to do |
|---|---|---|
| 0 | Success | |
| 1 | An API error (`error: <title>: <detail>` on stderr) or a failed operation | Read the error; do not retry blindly |
| 2 | Not signed in, no current team, or a usage error (`error: <field>: <message>`) | Sign in, pass `--team`, or fix the argument (see `cnp <command> --help`) |

- `Forbidden`: the user lacks the right. Say who has it (below), never try another way.
- `409`: an operation is in progress, the target is not ready, or the name is taken. Read the detail.
- An invalid name or value is refused before anything is sent: nothing happened.

## Who may do what

| | Role or level |
|---|---|
| Team | **manager** (adds and removes members, creates projects, changes packages) or **member** |
| Project | **viewer** (reads), **developer** (pushes to `dev`, deploys `staging`), **maintainer** (merges into `main`, deploys `prod`), **owner** (one per project, manages its members) |
| Platform | **platform admin**: every team; needs an interactive `cnp login` |

A manager acts on every project of the team without a level in it. The full table: <https://docs.cnp.1pacte.tech/concepts/levels-and-roles/>.

## Safety rules

- **Say what you will run before a write**, and get the user's explicit yes before anything that deletes, touches `prod`, changes members, levels or owners, changes a package (it changes what the team is charged), or revokes a token.
- **Never pass `--yes`** to a command that asks for confirmation unless the user said so for that command.
- **Never handle a secret value.** Do not ask for one in the conversation, never put one in a command argument or a file. The user sets it with `cnp secret set`, which reads a hidden prompt (see `cnp-deploy`).
- **AI tokens** (`cnp ai token create`, `cnp agent token create --ai`) show a content notice first: platform admins can read what is sent through the AI gateway. The user accepts it; never pass `--yes` for them (see `cnp-ai`).
- **Tokens.** `cnp token create <name> --scope read|write [--expires-in-days <1-90>]` prints its token once, on stdout. Create one only when asked, never print it back, never write it to a file in a repository. `CNP_TOKEN` set in the environment replaces the stored login. A token never carries platform admin, and cannot create another token. `cnp token list` and `cnp token revoke <id>` manage them.
- **`cnp admin …`** commands are for platform admins only (`cnp whoami` says it). Do not try them otherwise.
- **Never invent a flag.** Check `cnp <command> --help`; the installed version is the truth. [references/commands.md](references/commands.md) has every command and option.

## Next: the skill of the task

| The user wants to… | Skill |
|---|---|
| create or organise a project, choose its cloud, add a service, manage members, change packages, delete or restore | `cnp-projects` |
| release, deploy, promote, roll back, set secrets, expose a service | `cnp-deploy` |
| declare a database, write migrations, reset, back up or restore | `cnp-databases` |
| add sign-in to an application, manage its users | `cnp-sign-in` |
| use the AI gateway from a coding agent, create service agents, read AI spend | `cnp-ai` |
| understand why something failed, is blocked or is down; read logs and audit | `cnp-troubleshoot` |

If that skill is not installed, the user documentation covers the same: `cnp docs` opens it, or <https://docs.cnp.1pacte.tech/>.

## Common mistakes

| Mistake | Fix |
|---|---|
| Running `cnp team use` to act on another team | Pass `--team <team>` to the command |
| Parsing the human table | Add `-o json` |
| Retrying a `409` in a loop | `cnp operation watch` the operation it names, then try once |
| Treating `Forbidden` as a bug | Tell the user which role or level is needed and who has it |
| Guessing an option | `cnp <command> --help` |
