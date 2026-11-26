<!-- Copied from src/apps/docs/content/reference/cli.md of the cnp repository by scripts/sync_references.py. Do not edit: run the script again. -->

# CLI reference

Use the CNP platform: teams, projects, releases, deployments, databases, operations, audit, tokens and the catalogue.

**Usage**:

```console
$ cnp [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--api-url <str>`: URL of the platform API.  [env var: CNP_API_URL]
* `--help`: Show this message and exit.

**Commands**:

* `packages`: List the compute, storage and AI packages,...
* `login`: Sign in with the device flow.
* `docs`: Open the user documentation in the browser.
* `logout`: Sign out: forget the stored tokens and...
* `whoami`: Show who you are.
* `team`: Your teams and their members.
* `project`: The projects of a team and their members.
* `release`: The releases of a project: list, show,...
* `environment`: The environments of a project and their...
* `secret`: The secrets of an environment: names and...
* `database`: The databases of a project: list, show,...
* `auth`: The sign-in of a project's applications:...
* `operation`: Follow the long actions of the platform.
* `audit`: Who did what in a team or a project.
* `token`: Personal access tokens (use one with...
* `catalogue`: The platform services a project can use.
* `service`: The services of a project.
* `template`: The templates a service can be made from.
* `agent`: Service agents of a team: their levels,...
* `ai`: The AI gateway: a token for your agent,...
* `admin`: Platform admins only.

## `cnp packages`

List the compute, storage and AI packages, with their monthly prices.

**Usage**:

```console
$ cnp packages [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp login`

Sign in with the device flow.

**Usage**:

```console
$ cnp login [OPTIONS]
```

**Options**:

* `--no-browser`: Do not open the browser.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp docs`

Open the user documentation in the browser.

**Usage**:

```console
$ cnp docs [OPTIONS]
```

**Options**:

* `--no-browser`: Print the address without opening the browser.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp logout`

Sign out: forget the stored tokens and close the session.

**Usage**:

```console
$ cnp logout [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp whoami`

Show who you are.

**Usage**:

```console
$ cnp whoami [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp team`

Your teams and their members.

**Usage**:

```console
$ cnp team [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List your teams.
* `use`: Make a team the current one: the commands...
* `ai`: Show whether the team's AI keys may reach...
* `show`: Show a team, with its packages, what it...
* `overview`: Show observed team quotas, reservations,...
* `package`: Change the compute, storage or AI package...
* `digest`: The team's morning digest, written by...
* `member`: The members of a team.

### `cnp team list`

List your teams.

**Usage**:

```console
$ cnp team list [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team use`

Make a team the current one: the commands of a team act on it without --team.

**Usage**:

```console
$ cnp team use [OPTIONS] {team}
```

**Arguments**:

* `team`: Team name.  [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team ai`

Show whether the team's AI keys may reach non-EU models; --allow-non-eu or --eu-only changes it (managers).

**Usage**:

```console
$ cnp team ai [OPTIONS] [team]
```

**Arguments**:

* `team`: Team name (default: the current team).

**Options**:

* `--allow-non-eu`: Let the team's AI keys reach non-EU models.
* `--eu-only`: Restrict the team's AI keys to EU models.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team show`

Show a team, with its packages, what it reserves and uses, and the recommendations.

**Usage**:

```console
$ cnp team show [OPTIONS] [team]
```

**Arguments**:

* `team`: Team name (default: the current team).

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team overview`

Show observed team quotas, reservations, usage peaks and authorized project state.

**Usage**:

```console
$ cnp team overview [OPTIONS] [team]
```

**Arguments**:

* `team`: Team name (default: the current team).

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team package`

Change the compute, storage or AI package of the team on a cloud (managers only): an upgrade applies now, a downgrade on the 1st of next month. `--remove --cloud <key>` removes the team's packages on that cloud.

**Usage**:

```console
$ cnp team package [OPTIONS] [team]
```

**Arguments**:

* `team`: Team name (default: the current team).

**Options**:

* `--compute <str>`: Compute package, e.g. M.
* `--storage <str>`: Storage package, e.g. L.
* `--ai <str>`: AI package, e.g. S.
* `--cancel <compute|storage|ai>`: Cancel the scheduled downgrade of this kind.
* `--cloud <str>`: Cloud of the package (default: private). With --remove, the cloud to remove.
* `--remove`: Remove the team's packages on --cloud, and its tenant there.
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team digest`

The team's morning digest, written by CNP's platform agent at 07:00 (Europe/Paris).

**Usage**:

```console
$ cnp team digest [OPTIONS]
```

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp team member`

The members of a team.

**Usage**:

```console
$ cnp team member [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the members of the team.
* `add`: Add a member to the team (managers only).
* `remove`: Remove a member from the team (managers...

#### `cnp team member list`

List the members of the team.

**Usage**:

```console
$ cnp team member list [OPTIONS]
```

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp team member add`

Add a member to the team (managers only). Managers are named by a platform admin: cnp admin team member set-role.

**Usage**:

```console
$ cnp team member add [OPTIONS] {user}
```

**Arguments**:

* `user`: Username.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp team member remove`

Remove a member from the team (managers only).

**Usage**:

```console
$ cnp team member remove [OPTIONS] {user}
```

**Arguments**:

* `user`: Username.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp project`

The projects of a team and their members.

**Usage**:

```console
$ cnp project [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the projects of the team.
* `show`: Show a project and its environments, with...
* `config`: Show the latest ready project...
* `links`: Links to the project's repository, team...
* `images`: List the images of a project, newest first.
* `create`: Create a project, optionally with a first...
* `delete`: Delete a project (restorable for a while),...
* `restore`: Restore a deleted project, then follow its...
* `security`: The vulnerabilities of the latest security...
* `member`: The members of a project.

### `cnp project list`

List the projects of the team.

**Usage**:

```console
$ cnp project list [OPTIONS]
```

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project show`

Show a project and its environments, with the state of each and the release it reached.

**Usage**:

```console
$ cnp project show [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project config`

Show the latest ready project configuration, or the configuration reached by one environment.

**Usage**:

```console
$ cnp project config [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--env <prod|staging>`: Use the release reached in staging or prod.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project links`

Links to the project's repository, team Grafana, Argo CD and OpenBao that you may open. A link waits while
your access is being set up, and disappears as soon as you lose it; the tool itself checks your rights.

**Usage**:

```console
$ cnp project links [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--env <prod|staging>`: Aim the links at staging or prod.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project images`

List the images of a project, newest first.

**Usage**:

```console
$ cnp project images [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--service <str>`: Only the images of this service.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project create`

Create a project, optionally with a first service made from a template, then follow its operation.

**Usage**:

```console
$ cnp project create [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--owner <str>`: Username of the owner.  [required]
* `--description <str>`: Up to 200 characters.
* `--service <str>`: Name of a first service, made from --template (needs --template and --type).
* `--template <str>`: Template of the first service (cnp template list).
* `--type <web|private|worker>`: Type of the first service: web, private or worker.
* `--with-database`: Use the template's variant with a database.
* `--database <str>`: Name of the first service's database (default: the service's name).
* `--with-sign-in`: Declare a sign-in client for the first service, a web service, and its variables.
* `--cloud <str>`: Cloud of the project, never changed afterwards (default: private).
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project delete`

Delete a project (restorable for a while), then follow its operation.

**Usage**:

```console
$ cnp project delete [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project restore`

Restore a deleted project, then follow its operation.

**Usage**:

```console
$ cnp project restore [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project security`

The vulnerabilities of the latest security scan of main (the catalogue entry security-scan).

**Usage**:

```console
$ cnp project security [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp project member`

The members of a project.

**Usage**:

```console
$ cnp project member [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the members of a project.
* `add`: Add a member to a project at a level.
* `remove`: Remove a member from a project.
* `set-level`: Change the level of a member (the owner...
* `set-owner`: Make a member the owner of the project...

#### `cnp project member list`

List the members of a project.

**Usage**:

```console
$ cnp project member list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp project member add`

Add a member to a project at a level.

**Usage**:

```console
$ cnp project member add [OPTIONS] {project} {user}
```

**Arguments**:

* `project`: Project name.  [required]
* `user`: Username.  [required]

**Options**:

* `--level <viewer|developer|maintainer>`: viewer, developer or maintainer.  [required]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp project member remove`

Remove a member from a project.

**Usage**:

```console
$ cnp project member remove [OPTIONS] {project} {user}
```

**Arguments**:

* `project`: Project name.  [required]
* `user`: Username.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp project member set-level`

Change the level of a member (the owner moves with set-owner).

**Usage**:

```console
$ cnp project member set-level [OPTIONS] {project} {user} {level}:<viewer|developer|maintainer>
```

**Arguments**:

* `project`: Project name.  [required]
* `user`: Username.  [required]
* `level:<viewer|developer|maintainer>`: viewer, developer or maintainer.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp project member set-owner`

Make a member the owner of the project (the previous owner becomes maintainer).

**Usage**:

```console
$ cnp project member set-owner [OPTIONS] {project} {user}
```

**Arguments**:

* `project`: Project name.  [required]
* `user`: Username.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp release`

The releases of a project: list, show, deploy and watch.

**Usage**:

```console
$ cnp release [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the releases of a project, newest first.
* `show`: Show a release: its fields, its services...
* `deploy`: Deploy a ready release: confirm it in the...
* `watch`: Follow a release being built, then its...

### `cnp release list`

List the releases of a project, newest first.

**Usage**:

```console
$ cnp release list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp release show`

Show a release: its fields, its services and its changelog.

**Usage**:

```console
$ cnp release show [OPTIONS] {project} {version}
```

**Arguments**:

* `project`: Project name.  [required]
* `version`: Version of the release, with or without its v: v0.2.0 or 0.2.0.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp release deploy`

Deploy a ready release: confirm it in the manual mode, roll back or redeploy, then follow its operation.

**Usage**:

```console
$ cnp release deploy [OPTIONS] {project} {version}
```

**Arguments**:

* `project`: Project name.  [required]
* `version`: Version of the release, with or without its v: v0.2.0 or 0.2.0.  [required]

**Options**:

* `--env <prod|staging>`: Environment to deploy to.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp release watch`

Follow a release being built, then its deployment, then print the URLs: exit 0 if all succeeded, 1 if not.

The release is deployed first to the environment its configuration names, `staging` when it declares it, else
`prod`; in the mode `auto` of `prod` the promotion follows. Without a release in building or a deployment
running, it waits up to 10 minutes for one to start. A pipeline that releases nothing ends with `no release`. In
the manual mode it ends once the release is ready (in `prod`) or staged and says how to deploy it.

**Usage**:

```console
$ cnp release watch [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp environment`

The environments of a project and their deployments.

**Usage**:

```console
$ cnp environment [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the environments of a project.
* `show`: Show an environment and its deployments,...

### `cnp environment list`

List the environments of a project.

**Usage**:

```console
$ cnp environment list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp environment show`

Show an environment and its deployments, newest first.

**Usage**:

```console
$ cnp environment show [OPTIONS] {project} [env]:<prod|staging>
```

**Arguments**:

* `project`: Project name.  [required]
* `env:<prod|staging>`: Environment name.  [default: prod]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp secret`

The secrets of an environment: names and who set them, never values.

**Usage**:

```console
$ cnp secret [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the secrets of an environment:...
* `set`: Set the value of a secret, read from...

### `cnp secret list`

List the secrets of an environment: declared by the release, or set.

**Usage**:

```console
$ cnp secret list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp secret set`

Set the value of a secret, read from standard input or a hidden prompt; the pods read it at the next deployment.

**Usage**:

```console
$ cnp secret set [OPTIONS] {project} {name}
```

**Arguments**:

* `project`: Project name.  [required]
* `name`: Name of the secret, such as STRIPE_KEY.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp database`

The databases of a project: list, show, delete, reset and restore; read their tables, read-only.

**Usage**:

```console
$ cnp database [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the databases of a project, in each...
* `show`: Show a database: its size, its backups and...
* `delete`: Delete a database of an environment, with...
* `reset`: Create a database again, empty, then run...
* `restore`: Restore the database of `prod` in place to...
* `tables`: List a database's tables, with their...
* `describe`: Show a table's columns, keys and indexes.
* `rows`: Read a page of a table's rows, or export...
* `migration`: The migrations of a database, in the...

### `cnp database list`

List the databases of a project, in each environment.

**Usage**:

```console
$ cnp database list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--env <prod|staging>`: Only this environment (default: all).
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database show`

Show a database: its size, its backups and the window it can be restored to.

**Usage**:

```console
$ cnp database show [OPTIONS] {project} {database}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database delete`

Delete a database of an environment, with its data.

**Usage**:

```console
$ cnp database delete [OPTIONS] {project} {database}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]

**Options**:

* `--env <prod|staging>`: Environment of the database.  [required]
* `--yes`: Confirm without typing the database's name.
* `--no-wait`: Return once the action is accepted.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database reset`

Create a database again, empty, then run the migrations and the seed of the release deployed.

**Usage**:

```console
$ cnp database reset [OPTIONS] {project} {database}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]

**Options**:

* `--env <prod|staging>`: Environment (`prod` is refused).  [default: staging]
* `--yes`: Confirm without typing the database's name.
* `--no-wait`: Return once the action is accepted.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database restore`

Restore the database of `prod` in place to its state at a time, then follow the redeployment that comes after.

**Usage**:

```console
$ cnp database restore [OPTIONS] {project} {database}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]

**Options**:

* `--to <str>`: Point in time: RFC 3339, or a local time without an offset.  [required]
* `--yes`: Confirm without typing the database's name.
* `--no-wait`: Return once the action is accepted.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database tables`

List a database's tables, with their estimated rows and size.

**Usage**:

```console
$ cnp database tables [OPTIONS] {project} {database}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]

**Options**:

* `--env <prod|staging>`: Environment (default: staging).  [default: staging]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database describe`

Show a table's columns, keys and indexes.

**Usage**:

```console
$ cnp database describe [OPTIONS] {project} {database} {table}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]
* `table`: Table: <schema>.<table>, or <table> for the schema public.  [required]

**Options**:

* `--env <prod|staging>`: Environment (default: staging).  [default: staging]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp database rows`

Read a page of a table's rows, or export them as CSV. Read-only.

**Usage**:

```console
$ cnp database rows [OPTIONS] {project} {database} {table}
```

**Arguments**:

* `project`: Project name.  [required]
* `database`: Name of the database.  [required]
* `table`: Table: <schema>.<table>, or <table> for the schema public.  [required]

**Options**:

* `--where <str>`: A filter, repeated: column=value, column!=value, column<value, column>value, column~text, column=null, column!=null.
* `--order <str>`: <column> or <column>:desc.
* `--limit <int range>`: Rows of the page.  [default: 100; 1<=x<=1000]
* `--after <str>`: The cursor of the next page, as printed after a page.
* `--env <prod|staging>`: Environment (default: staging).  [default: staging]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--format <text|json|csv>`: text, json, or csv (up to 10 000 rows, uncut).  [default: text]
* `--help`: Show this message and exit.

### `cnp database migration`

The migrations of a database, in the repository.

**Usage**:

```console
$ cnp database migration [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `new`: Create an empty migration file for a...

#### `cnp database migration new`

Create an empty migration file for a database declared in cnp-config.yaml, under db/<database>/migrations/.

**Usage**:

```console
$ cnp database migration new [OPTIONS] {database} {label}
```

**Arguments**:

* `database`: Name of the database.  [required]
* `label`: What the migration does: lowercase letters, digits and underscores.  [required]

**Options**:

* `--help`: Show this message and exit.

## `cnp auth`

The sign-in of a project's applications: realms, and their users.

**Usage**:

```console
$ cnp auth [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the realms of a project, one per...
* `show`: Show the realm of an environment: its...
* `users`: The users of an application, found by e-mail.

### `cnp auth list`

List the realms of a project, one per environment.

**Usage**:

```console
$ cnp auth list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp auth show`

Show the realm of an environment: its issuer, its clients and what it costs this month.

**Usage**:

```console
$ cnp auth show [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp auth users`

The users of an application, found by e-mail.

**Usage**:

```console
$ cnp auth users [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the users of an application.
* `show`: Show a user.
* `create`: Create a user.
* `reset-password`: Give a user a new temporary password.
* `disable`: Disable a user: they can no longer sign in.
* `enable`: Enable a user again.
* `delete`: Delete a user, for good.

#### `cnp auth users list`

List the users of an application.

**Usage**:

```console
$ cnp auth users list [OPTIONS] {project}
```

**Arguments**:

* `project`: Project name.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--search <str>`: Only the users whose e-mail or name contains this.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp auth users show`

Show a user.

**Usage**:

```console
$ cnp auth users show [OPTIONS] {project} {email}
```

**Arguments**:

* `project`: Project name.  [required]
* `email`: E-mail of the user.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp auth users create`

Create a user. The temporary password is printed once, on stdout.

**Usage**:

```console
$ cnp auth users create [OPTIONS] {project} {email}
```

**Arguments**:

* `project`: Project name.  [required]
* `email`: E-mail of the user.  [required]

**Options**:

* `--first-name <str>`: First name.  [required]
* `--last-name <str>`: Last name.  [required]
* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp auth users reset-password`

Give a user a new temporary password. It is printed once, on stdout.

**Usage**:

```console
$ cnp auth users reset-password [OPTIONS] {project} {email}
```

**Arguments**:

* `project`: Project name.  [required]
* `email`: E-mail of the user.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp auth users disable`

Disable a user: they can no longer sign in.

**Usage**:

```console
$ cnp auth users disable [OPTIONS] {project} {email}
```

**Arguments**:

* `project`: Project name.  [required]
* `email`: E-mail of the user.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp auth users enable`

Enable a user again.

**Usage**:

```console
$ cnp auth users enable [OPTIONS] {project} {email}
```

**Arguments**:

* `project`: Project name.  [required]
* `email`: E-mail of the user.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp auth users delete`

Delete a user, for good.

**Usage**:

```console
$ cnp auth users delete [OPTIONS] {project} {email}
```

**Arguments**:

* `project`: Project name.  [required]
* `email`: E-mail of the user.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--yes`: Confirm without typing the user's e-mail.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp operation`

Follow the long actions of the platform.

**Usage**:

```console
$ cnp operation [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the operations.
* `show`: Show an operation and its steps.
* `watch`: Follow an operation until it ends: exit 0...
* `retry`: Retry a failed operation from the step...

### `cnp operation list`

List the operations.

**Usage**:

```console
$ cnp operation list [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--team <str>`: Only this team.
* `--project <str>`: Only this project.
* `--status <str>`: queued, running, succeeded or failed.
* `--help`: Show this message and exit.

### `cnp operation show`

Show an operation and its steps.

**Usage**:

```console
$ cnp operation show [OPTIONS] {id}
```

**Arguments**:

* `id`: Id of the operation.  [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp operation watch`

Follow an operation until it ends: exit 0 if it succeeded, 1 if it failed.

**Usage**:

```console
$ cnp operation watch [OPTIONS] {id}
```

**Arguments**:

* `id`: Id of the operation.  [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp operation retry`

Retry a failed operation from the step reached, then follow it.

**Usage**:

```console
$ cnp operation retry [OPTIONS] {id}
```

**Arguments**:

* `id`: Id of the operation.  [required]

**Options**:

* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp audit`

Who did what in a team or a project.

**Usage**:

```console
$ cnp audit [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the audit events of a project...

### `cnp audit list`

List the audit events of a project (--project) or of the team.

**Usage**:

```console
$ cnp audit list [OPTIONS]
```

**Options**:

* `--project <str>`: Only this project (default: the whole team).
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--limit <int range>`: Number of events (at most 500).  [default: 100; 1<=x<=500]
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp token`

Personal access tokens (use one with CNP_TOKEN).

**Usage**:

```console
$ cnp token [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `create`: Create a token.
* `list`: List your tokens (never their values).
* `revoke`: Revoke a token.

### `cnp token create`

Create a token. It is printed once, on stdout: keep it, it cannot be shown again.

**Usage**:

```console
$ cnp token create [OPTIONS] {name}
```

**Arguments**:

* `name`: Lowercase letters, digits and hyphens.  [required]

**Options**:

* `--scope <read|write>`: read, or write (read and write).  [required]
* `--expires-in-days <int range>`: Lifetime in days (at most 90).  [default: 90; 1<=x<=90]
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp token list`

List your tokens (never their values).

**Usage**:

```console
$ cnp token list [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp token revoke`

Revoke a token.

**Usage**:

```console
$ cnp token revoke [OPTIONS] {id}
```

**Arguments**:

* `id`: Id of the token.  [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp catalogue`

The platform services a project can use.

**Usage**:

```console
$ cnp catalogue [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the services.
* `show`: Show a service: purpose, usage,...

### `cnp catalogue list`

List the services.

**Usage**:

```console
$ cnp catalogue list [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp catalogue show`

Show a service: purpose, usage, configuration, quotas and cost.

**Usage**:

```console
$ cnp catalogue show [OPTIONS] {entry}
```

**Arguments**:

* `entry`: Name of the service.  [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp service`

The services of a project.

**Usage**:

```console
$ cnp service [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `add`: Add a service to a project from a...
* `show`: Show a service as the release an...

### `cnp service add`

Add a service to a project from a template, follow its operation, then print its merge request.

**Usage**:

```console
$ cnp service add [OPTIONS] {project} {service}
```

**Arguments**:

* `project`: Project name.  [required]
* `service`: Name of the new service.  [required]

**Options**:

* `--template <str>`: Template of the service (cnp template list).  [required]
* `--type <web|private|worker>`: web, private or worker.  [required]
* `--with-database`: Use the template's variant with a database.
* `--database <str>`: Name of the database (default: the service's name); needs --with-database.
* `--with-sign-in`: Declare a sign-in client for the service, a web service, and its variables.
* `--merge`: Merge the merge request once its pipeline passes.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp service show`

Show a service as the release an environment reached declares it: its type, its replicas there and its high availability.

**Usage**:

```console
$ cnp service show [OPTIONS] {project} {service}
```

**Arguments**:

* `project`: Project name.  [required]
* `service`: Name of the service.  [required]

**Options**:

* `--env <prod|staging>`: Environment.  [default: prod]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp template`

The templates a service can be made from.

**Usage**:

```console
$ cnp template [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the templates: their stack, the types...

### `cnp template list`

List the templates: their stack, the types of service they fit and whether they have a variant with a database.

**Usage**:

```console
$ cnp template list [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp agent`

Service agents of a team: their levels, budget, tokens and sessions.

**Usage**:

```console
$ cnp agent [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `create`: Create a service agent (managers).
* `list`: List the team's agents.
* `show`: Show an agent.
* `stop`: Stop an agent: its tokens are refused at...
* `start`: Start a stopped agent again.
* `delete`: Delete an agent: its tokens are revoked...
* `set-level`: Give an agent a level on a project, change...
* `token`: Tokens of a service agent.
* `session`: Sessions of agents through the MCP server,...

### `cnp agent create`

Create a service agent (managers).

**Usage**:

```console
$ cnp agent create [OPTIONS] {name}
```

**Arguments**:

* `name`: Lowercase letters, digits and hyphens.  [required]

**Options**:

* `--level <str>`: <project>=<level>, repeatable.
* `--budget <str>`: Monthly AI budget in euros, within the team's envelope.  [default: 0]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent list`

List the team's agents.

**Usage**:

```console
$ cnp agent list [OPTIONS]
```

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent show`

Show an agent.

**Usage**:

```console
$ cnp agent show [OPTIONS] {name}
```

**Arguments**:

* `name`: [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent stop`

Stop an agent: its tokens are refused at once.

**Usage**:

```console
$ cnp agent stop [OPTIONS] {name}
```

**Arguments**:

* `name`: [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent start`

Start a stopped agent again.

**Usage**:

```console
$ cnp agent start [OPTIONS] {name}
```

**Arguments**:

* `name`: [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent delete`

Delete an agent: its tokens are revoked and its levels removed.

**Usage**:

```console
$ cnp agent delete [OPTIONS] {name}
```

**Arguments**:

* `name`: [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent set-level`

Give an agent a level on a project, change it, or remove it with `none`.

**Usage**:

```console
$ cnp agent set-level [OPTIONS] {name} {project} {level}
```

**Arguments**:

* `name`: [required]
* `project`: [required]
* `level`: viewer, developer, maintainer or owner; none removes it.  [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent token`

Tokens of a service agent.

**Usage**:

```console
$ cnp agent token [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `create`: Create a token of an agent.
* `list`: List an agent's tokens (never their values).
* `revoke`: Revoke a token of an agent.

#### `cnp agent token create`

Create a token of an agent. It is printed once, on stdout. With --ai, the AI key is printed too.

Each AI key carries the agent's full monthly budget; the team's envelope caps the total.

**Usage**:

```console
$ cnp agent token create [OPTIONS] {name}
```

**Arguments**:

* `name`: [required]

**Options**:

* `--name <str>`: The token's name.  [default: default]
* `--scope <read|write>`: read, or write (read and write).  [default: read]
* `--ai`: Also lets the token call the AI gateway.
* `--expires-in-days <int range>`: [default: 90; 1<=x<=90]
* `--yes`: With --ai, accept the content notice without asking.
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp agent token list`

List an agent's tokens (never their values).

**Usage**:

```console
$ cnp agent token list [OPTIONS] {name}
```

**Arguments**:

* `name`: [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp agent token revoke`

Revoke a token of an agent.

**Usage**:

```console
$ cnp agent token revoke [OPTIONS] {name} {id}
```

**Arguments**:

* `name`: [required]
* `id`: [required]

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp agent session`

Sessions of agents through the MCP server, replayed call by call.

**Usage**:

```console
$ cnp agent session [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the sessions you may read: yours,...
* `show`: Replay a session, one line per tool call.

#### `cnp agent session list`

List the sessions you may read: yours, your team's as a manager, all as a platform admin.

**Usage**:

```console
$ cnp agent session list [OPTIONS]
```

**Options**:

* `--team <str>`: Only the sessions on this team.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp agent session show`

Replay a session, one line per tool call.

**Usage**:

```console
$ cnp agent session show [OPTIONS] {id}
```

**Arguments**:

* `id`: [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp ai`

The AI gateway: a token for your agent, and your team's AI use.

**Usage**:

```console
$ cnp ai [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `usage`: What the team spent this month through the...
* `token`: AI tokens: for the AI gateway only, bound...

### `cnp ai usage`

What the team spent this month through the AI gateway, by person or agent and by model.

**Usage**:

```console
$ cnp ai usage [OPTIONS]
```

**Options**:

* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp ai token`

AI tokens: for the AI gateway only, bound to one team.

**Usage**:

```console
$ cnp ai token [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `create`: Create an AI token for a team whose AI...

#### `cnp ai token create`

Create an AI token for a team whose AI package is not `none`. Printed once, on stdout. It is the API
key of OpenAI-compatible tools such as OpenCode (provider base URL https://ai.<instance domain>/v1), and
ANTHROPIC_AUTH_TOKEN of Claude Code (ANTHROPIC_BASE_URL https://ai.<instance domain>).

**Usage**:

```console
$ cnp ai token create [OPTIONS]
```

**Options**:

* `--name <str>`: The token's name.  [default: ai]
* `--expires-in-days <int range>`: Lifetime in days (at most 90).  [default: 90; 1<=x<=90]
* `--team <str>`: Team to act on (default: CNP_TEAM, then the team set by cnp team use).
* `--yes`: Accept the content notice without asking.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

## `cnp admin`

Platform admins only.

**Usage**:

```console
$ cnp admin [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `consumption`: What each team consumes and is charged...
* `team`: Every team of the platform.
* `operation`: The operations of the whole platform.
* `audit`: The audit trail of the whole platform.

### `cnp admin consumption`

What each team consumes and is charged over the same window, then what the platform consumes of its nodes.

**Usage**:

```console
$ cnp admin consumption [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp admin team`

Every team of the platform.

**Usage**:

```console
$ cnp admin team [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List every team with its packages, their...
* `show`: Show a team, with the same section...
* `create`: Create a team, then follow its operation.
* `delete`: Delete a team (restorable for a while),...
* `restore`: Restore a deleted team, then follow its...
* `package`: Change the packages of any team on a...
* `member`: The members of any team.

#### `cnp admin team list`

List every team with its packages, their monthly price, its sign-in and observability charges and its charge
of the month, then what the whole platform charges this month and how.

**Usage**:

```console
$ cnp admin team list [OPTIONS]
```

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin team show`

Show a team, with the same section Packages as cnp team show.

**Usage**:

```console
$ cnp admin team show [OPTIONS] {team}
```

**Arguments**:

* `team`: Team name.  [required]

**Options**:

* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin team create`

Create a team, then follow its operation.

**Usage**:

```console
$ cnp admin team create [OPTIONS] {team}
```

**Arguments**:

* `team`: Team name.  [required]

**Options**:

* `--manager <str>`: Username of a manager (repeatable).
* `--member <str>`: Username of a member (repeatable).
* `--compute <str>`: Compute package (default: the default of the catalogue).
* `--storage <str>`: Storage package (default: the default of the catalogue).
* `--ai <str>`: AI package (default: none).
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin team delete`

Delete a team (restorable for a while), then follow its operation.

**Usage**:

```console
$ cnp admin team delete [OPTIONS] {team}
```

**Arguments**:

* `team`: Team name.  [required]

**Options**:

* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin team restore`

Restore a deleted team, then follow its operation.

**Usage**:

```console
$ cnp admin team restore [OPTIONS] {team}
```

**Arguments**:

* `team`: Team name.  [required]

**Options**:

* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin team package`

Change the packages of any team on a cloud, applied at once in both directions; a downgrade is refused if the team reserves more. `--remove --cloud <key>` removes the team's packages on that cloud.

**Usage**:

```console
$ cnp admin team package [OPTIONS] {team}
```

**Arguments**:

* `team`: Team name.  [required]

**Options**:

* `--compute <str>`: Compute package, e.g. M.
* `--storage <str>`: Storage package, e.g. L.
* `--ai <str>`: AI package, e.g. S.
* `--cloud <str>`: Cloud of the package (default: private). With --remove, the cloud to remove.
* `--remove`: Remove the team's packages on --cloud, and its tenant there.
* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin team member`

The members of any team.

**Usage**:

```console
$ cnp admin team member [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `set-role`: Set the role of a user in any team, even a...

##### `cnp admin team member set-role`

Set the role of a user in any team, even a team without manager.

**Usage**:

```console
$ cnp admin team member set-role [OPTIONS] {team} {user} {role}:<member|manager>
```

**Arguments**:

* `team`: Team name.  [required]
* `user`: Username.  [required]
* `role:<member|manager>`: manager or member.  [required]

**Options**:

* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp admin operation`

The operations of the whole platform.

**Usage**:

```console
$ cnp admin operation [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the operations of every team.
* `retry`: Retry a failed operation from the step...

#### `cnp admin operation list`

List the operations of every team.

**Usage**:

```console
$ cnp admin operation list [OPTIONS]
```

**Options**:

* `--status <str>`: queued, running, succeeded or failed.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

#### `cnp admin operation retry`

Retry a failed operation from the step reached, then follow it.

**Usage**:

```console
$ cnp admin operation retry [OPTIONS] {id}
```

**Arguments**:

* `id`: Id of the operation.  [required]

**Options**:

* `--no-wait`: Return once the action is accepted.
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.

### `cnp admin audit`

The audit trail of the whole platform.

**Usage**:

```console
$ cnp admin audit [OPTIONS] COMMAND [ARGS]...
```

**Options**:

* `--help`: Show this message and exit.

**Commands**:

* `list`: List the audit events of the whole platform.

#### `cnp admin audit list`

List the audit events of the whole platform.

**Usage**:

```console
$ cnp admin audit list [OPTIONS]
```

**Options**:

* `--limit <int range>`: Number of events (at most 500).  [default: 100; 1<=x<=500]
* `-o, --output <table|json>`: table (default) or json.  [default: table]
* `--help`: Show this message and exit.
