---
name: cnp-databases
description: Manage the PostgreSQL databases of a project on CNP, 1pacte's platform. Declare a database in cnp-config.yaml, wire DATABASE_URL and the other connection variables, write dbmate migrations with cnp database migration new, keep them compatible with the previous release, follow migrations during a deployment, reset staging, connect over TLS with verify-full, make a database highly available in prod with ha, enable backups and restore prod to a point in time (private cloud only, not OVH or Azure), read a database's tables, structure and rows read-only with cnp database tables, describe and rows, and delete a database. Use when the user mentions a database, its tables or rows, PostgreSQL, a migration, a schema change, a seed, a backup or a restore on CNP.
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
    backups: false        # prod only; private cloud only (not ovh, not azure)
    ha: false             # prod only: a synchronous replica in another zone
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
| `url` | `postgresql://<sql name>:<password>@db-<name>-rw:5432/<sql name>?sslmode=verify-full&sslrootcert=/etc/cnp-ca/ca.crt` |
| `host`, `port` | `db-<name>-rw`, `5432` |
| `name`, `user` | `<sql name>`: the name with its dashes turned into underscores |
| `password` | the password |

**Always TLS.** The database refuses plain-text connections, and the client must check its certificate against the platform's authority, `/etc/cnp-ca/ca.crt`, mounted in every service and migration Job (`PGSSLROOTCERT` names it). Use the `url` as it is: psycopg, sqlx and postgres.js read `sslmode` and `sslrootcert` from it. A driver that takes them as options must get `verify-full` and that file. Never write `sslmode=disable`, `prefer` or `require` in code that runs on CNP: the first is refused, the others do not check who answers. `PGSSLROOTCERT` and `NODE_EXTRA_CA_CERTS` are reserved: a service cannot declare them.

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

Try them locally against a throwaway PostgreSQL (plain text is fine there, never on CNP):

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

## Read its tables and rows

Read-only: nothing here changes a database. `--env` is `staging` by default; a table is `<schema>.<table>`, or `<table>` in `public`.

```sh
cnp database tables <project> <database> [--env prod]                 # tables, estimated rows and size
cnp database describe <project> <database> <table> [--env prod]       # columns, keys, indexes
cnp database rows <project> <database> <table> --where status=paid --where 'total>100' --order total:desc --limit 20
cnp database rows <project> <database> <table> --after <cursor>       # next page: the cursor is printed after a page
cnp database rows <project> <database> <table> --format csv > out.csv # up to 10 000 rows
```

- `--where`, repeated: `column=value`, `!=`, `<`, `>`, `column~text` (contains), `column=null`, `column!=null`. `--limit` 1 to 1000 (100 by default).
- Tables and structure: any level, and a team manager. Rows of `staging`: a **developer** or above; rows of `prod`: a **maintainer** or the owner. Rows need a level of the user's own on the project.
- Needs an interactive `cnp login`: a personal token (`CNP_TOKEN`) reads neither tables nor rows. Every read of rows is in the project's audit (table and filters, never the values).
- Rows are the users' data, often personal: read only what the task needs, prefer `describe` or a filtered page to a full export, and never paste rows into anything outside the conversation.
- Refusals: *Sign in again to read databases* → `cnp login`. *Redeploy the environment once to enable reading this database* → the database predates reading; redeploy its release (see `cnp-deploy`), with the user's yes in `prod`. *The query took too long* → filter or order on an indexed column (5 seconds a page). A table with no primary key pages by position: rows may shift between pages.

## Change its size, keep it up

A larger `storage` grows the volume in place; a smaller one changes nothing. New `resources` restart the database's pod: a few seconds without the database when it has one instance.

`ha: true` runs two instances in `prod`, in two zones: a primary and a synchronous replica, so a failover loses no committed write. `db-<name>-rw` always points at the primary, so the URL does not change. Set on an existing database, the replica is cloned at the next deployment to `prod`, without stopping it. It **doubles the database's CPU, memory and storage** in the team's packages: tell the user before adding it. `staging` ignores it. `cnp database show <project> <database>` gives the row *HA*.

## Reset staging

When `staging`'s data drifted: the database is recreated empty, then gets the migrations and the seed of the release `staging` runs. Its services lose their connections meanwhile. Refused in `prod`.

```sh
cnp database reset <project> <database>
```

It asks the user to type the database's name. Let the user confirm it; pass `--yes` only if they told you to.

## Backups and restore

Only on the private cloud: on OVH and Azure, a release with `backups: true` is rejected and `cnp database restore` is refused, both with `backups are not offered on cloud ovh yet` (`azure` on Azure). There, the data last as long as the cluster: when it comes back, the databases start empty and the migrations (and in `staging` the seed) run again. `cnp project show <project>` gives the project's cloud.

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
| `backups: true` on an OVH or Azure project | Not offered there; keep the project on `private` for backups |
| `sslmode=disable` or `require` in a service's connection | Use the `url` property as it is (`verify-full`) |
| Running SQL by hand to look at data | `cnp database tables`, `describe` and `rows`, read-only |
| Adding `ha: true` silently | It doubles the database's share of the packages: tell the user |
