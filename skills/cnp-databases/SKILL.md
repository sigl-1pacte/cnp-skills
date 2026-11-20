---
name: cnp-databases
description: Manage the PostgreSQL databases of a project on CNP, 1pacte's platform. Declare a database in cnp-config.yaml, wire DATABASE_URL and the other connection variables, write dbmate migrations with cnp database migration new, keep them compatible with the previous release, follow migrations during a deployment, reset staging, enable backups and restore prod to a point in time, and delete a database. Use when the user mentions a database, PostgreSQL, a migration, a schema change, a seed, a backup or a restore on CNP.
---

# Databases on CNP

A project declares PostgreSQL databases in `cnp-config.yaml`. CNP creates each one in an environment when a release that declares it is deployed there, runs its migrations before the new pods start, and gives the services its connection variables. Its password never goes through Git, and nothing outside the project's namespace reaches it.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. A **developer** works on `staging`; a **maintainer** also restores and deletes in `prod`.

## Declare a database

```yaml
version: 2
databases:
  main:
    storage: 1Gi          # 1Gi to 100Gi; grows, never shrinks
    resources: {cpu: 100m, memory: 256Mi}
    backups: false        # prod only
services:
  api:
    type: web
    command: [uvicorn, api.main:app, --host, 0.0.0.0, --port, "8000"]
    port: 8000
    depends: [main]       # wait at each start until the database accepts connections
    variables:
      DATABASE_URL: {database: main, property: url}
```

- Name: lowercase letters, digits and dashes, starting with a letter, at most 40; not ending in `-ca`, `-server`, `-replication`, `-app` or `-superuser`.
- Every declared database must be read by at least one service variable.
- Without `depends`, the service may start first and must retry its connection.
- A template variant does all this for you: `--with-database` on `cnp service add` or `cnp project create` (see `cnp-projects`).

| `property` | Value |
|---|---|
| `url` | `postgresql://<sql name>:<password>@db-<name>-rw:5432/<sql name>` |
| `host`, `port` | `db-<name>-rw`, `5432` |
| `name`, `user` | `<sql name>`: the name with its dashes turned into underscores |
| `password` | the password |

Every field: [references/configuration.md](references/configuration.md).

## Write a migration

Migrations are plain SQL files run by dbmate: `db/<database>/migrations/<YYYYMMDDHHMMSS>_<label>.sql`, timestamp in UTC, label in lowercase letters, digits and underscores. Create the file with the CLI, from the root of the repository (offline, no API call):

```sh
cnp database migration new <database> <label>
```

```sql
-- migrate:up
ALTER TABLE products ADD COLUMN price_cents integer;

-- migrate:down
ALTER TABLE products DROP COLUMN price_cents;
```

- The up block is required. CNP never runs the down block: undo with a new migration.
- Each file runs in a transaction and is rolled back whole when it fails. A statement that cannot run in one (`CREATE INDEX CONCURRENTLY`) needs `-- migrate:up transaction:false`, and is not rolled back.
- **Never change or remove a migration already on the target branch**: the job `cnp-databases` fails the merge request. Write a new one.
- **Stay compatible with the previous release**, since a rollback runs no migration backwards. Add a column nullable or with a default, and make it required one release later; stop reading a column in one release, drop it in the next; rename by adding, copying, switching, then dropping later.
- `db/<database>/seed.sql` is the data `staging` starts with; it never runs in `prod`.

Try them locally against a throwaway PostgreSQL:

```sh
docker run --rm -d --name pg -e POSTGRES_PASSWORD=dev -e POSTGRES_DB=main -p 5432:5432 postgres:17
export DATABASE_URL="postgresql://postgres:dev@localhost:5432/main?sslmode=disable"
dbmate --migrations-dir db/main/migrations --no-dump-schema up
docker stop pg
```

## Follow a deployment

`cnp release watch <project>` (see `cnp-deploy`) shows two more steps when a release declares a database: `databases` (creates it, or applies its size, resources and backups; a creation takes minutes) and `migrations` (one line per database: the files applied, or `no migration to apply`). A failing migration fails the deployment with the file and the message; the previous pods keep serving. Fix it in a new release.

```sh
cnp database list <project> [--env prod|staging]
cnp database show <project> <database> [--env staging]
```

States: `ready`, `creating`, `resetting`, `restoring`, `deleting`, `down`, `failed`, `hibernated` (the project is deleted), `absent` (declared, no instance yet); and `declared` or `undeclared` by the latest ready release. One operation at a time runs on an environment: a deployment and a database operation never run together.

## Reset staging

When `staging`'s data drifted: the database is recreated empty, then gets the migrations and the seed of the release `staging` runs. Its services lose their connections meanwhile. Refused in `prod`.

```sh
cnp database reset <project> <database>
```

It asks the user to type the database's name. Let the user confirm it; pass `--yes` only if they told you to.

## Backups and restore

`backups: true` (prod only) starts at the next deployment to `prod`: continuous log archiving, a base backup every day at 03:00 UTC, kept 7 days. Setting it back to `false` **deletes the backups** at the next deployment: warn the user. `cnp database show <project> <database>` prints the last base backup and the earliest time a restore accepts.

A **maintainer** restores `prod` in place to an RFC 3339 instant inside the window:

```sh
cnp database restore <project> <database> --to 2026-11-05T15:40:00Z
```

**Everything written after that time is lost.** Show the user the time and that loss, and get their yes; the command also asks them to type the name (`--yes` only on their word). Name, host and password stay the same; CNP then redeploys the release `prod` runs, which reapplies the later migrations.

## Delete a database

Removing it from `cnp-config.yaml` deletes nothing: it stays `undeclared`, with its data, backups and share of the packages. Only an explicit command deletes data, credentials and backups, for good:

```sh
cnp database delete <project> <database> --env prod|staging
```

`--env` is required; a maintainer deletes anywhere, a developer in `staging`. It is refused while the latest ready release still declares it there, while the release being deployed refers to it, or while an operation runs. Confirm with the user, naming database and environment.

## Common mistakes

| Mistake | Fix |
|---|---|
| Editing a migration already merged | Write a new migration |
| Dropping or renaming a column in one release | Two releases: add and switch first, drop later |
| Writing the password in the file | Use `{database: <name>, property: …}` variables |
| Removing the database from the file to delete it | `cnp database delete … --env …`, after the user's yes |
| Passing `--yes` on reset, restore or delete | Let the user confirm, unless they told you otherwise |
| Expecting `staging` to have backups | Only `prod` is backed up |
