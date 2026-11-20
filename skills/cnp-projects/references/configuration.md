<!-- Copied from src/apps/docs/content/reference/configuration.md of the cnp repository by scripts/sync_references.py. Do not edit: run the script again. -->

# Configuration reference

The file `cnp-config.yaml` at the root of a project's repository declares its services and its pipeline. A name written in angle brackets (`<name>`, `<entry>`) stands for a key you choose. A field marked *required* must be present in its parent.

| Path | Type | Required | Description |
|---|---|---|---|
| `version` | integer | yes | The version of the file format, 2. |
| `databases` | mapping | no | The PostgreSQL databases of the project, by name. A service reads one through a variable, and lists it in `depends` to wait for it at startup. Keys: lowercase letters, digits and dashes, starting with a letter, at most 40 characters. |
| `databases.<name>` | mapping | yes | One PostgreSQL database, named by its key. |
| `databases.<name>.storage` | string | no | The size of the database's volume, from `1Gi` to `100Gi`. |
| `databases.<name>.resources` | mapping | no | The CPU and memory the database requests, counted in the team's quota. |
| `databases.<name>.resources.cpu` | string | no | The CPU requested, in millicores: a number and `m`, such as `100m`. |
| `databases.<name>.resources.memory` | string | no | The memory requested, which is also its limit: a number and `Mi` or `Gi`, such as `256Mi`. |
| `databases.<name>.backups` | boolean | no | Whether the database is backed up. |
| `services` | mapping | no | The services of the project, by name; a project may have none. Keys: lowercase letters, digits and dashes, starting with a letter, at most 40 characters. |
| `services.<name>` | mapping | yes | One service, named by its key: the folder `services/<name>`. |
| `services.<name>.type` | string | yes | The type of the service: web (public), private (inside the cluster) or worker (no port). |
| `services.<name>.stack` | string | no | The stack of the service: python (the default), sveltekit, react or rust. It decides how CNP builds the service's image. |
| `services.<name>.command` | list of strings | no | The entrypoint of the service's image: the command and its arguments, at least one. Required for stack python; optional for the other stacks, whose image has its own entrypoint. |
| `services.<name>.depends` | list of strings | no | The services and databases of the project this service needs ready before it starts: it waits for each one's readiness, and calls them. A name declared in `databases` is always that database, so a service may depend on a database named after a service. A service listed must have a port; cycles are refused. |
| `services.<name>.calls` | list of strings or mappings | no | The services of the project this service calls at runtime without waiting for them; cycles are allowed. Each must have a port. For stack react, whose app runs in the browser, each entry lists the paths relayed to that service, `{api: [/todos]}`: the app's `/api/todos` reaches the service's `/todos`, and nothing else under `/api/` is relayed. For the other stacks, an entry is a service's name, called inside the cluster. |
| `services.<name>.port` | integer | no | The port the service listens on, between 1024 and 65535. Required for web and private, refused for worker. CNP sets the variable PORT to it. |
| `services.<name>.health` | string | no | The path probed with HTTP GET for readiness, starting with `/`. Optional for web and private, refused for worker. Without it, readiness is a TCP connection to the port. |
| `services.<name>.preview` | string | no | The page of the service shown as its preview in the portal: a path starting with `/`, at most 200 characters, which may carry a query string; no host, no `..` segment, no whitespace. Optional for web, refused for private and worker. Without it, the preview is the service's root, `/`. |
| `services.<name>.replicas` | integer | no | The number of replicas, between 1 and 3. |
| `services.<name>.resources` | mapping | no | The CPU and memory the service requests, counted in the team's quota. |
| `services.<name>.resources.cpu` | string | no | The CPU requested, in millicores: a number and `m`, such as `100m`. |
| `services.<name>.resources.memory` | string | no | The memory requested, which is also its limit: a number and `Mi` or `Gi`, such as `256Mi`. |
| `services.<name>.variables` | mapping | no | The variables of the service's environment, by name. Names: uppercase letters, digits and underscores, starting with a letter, at most 64 characters; not PORT, not starting with CNP_. A value is plain text, in the repository: never a secret; or a property of a database of the project, as `{database: <name>, property: url}`. |
| `services.<name>.variables.<NAME>` | string or mapping | yes | One variable, named by its key; its value is plain text put into the environment, or a property of a database. |
| `services.<name>.variables.<NAME>.database` | string | yes | The name of the database, a key of `databases`. |
| `services.<name>.variables.<NAME>.property` | string | yes | The property of the database put into the variable: url, host, port, name, user or password. |
| `services.<name>.secrets` | list of strings | no | The names of the project's secrets the service reads, with the rule of variable names. Two services that list a name get the same value. |
| `environments` | mapping | no | The settings of each environment. Only staging and prod exist; prod exists whether or not it is listed, and declaring staging adds it: a release then goes to staging first and reaches prod by promotion. |
| `environments.staging` | mapping | no | Optional: declares `staging`. Without it, the project has `prod` only. |
| `environments.staging.deploy` | string | no | `auto` (default) or `manual`. |
| `environments.prod` | mapping | no | The settings of `prod`, which exists whether or not it is listed. |
| `environments.prod.deploy` | string | no | auto deploys every release as soon as it is made (to prod, once staging reached it); manual waits for a person to deploy it. The default depends on the environment: staging is auto; prod is auto, or manual when the project has a staging. |
| `pipeline` | mapping | no | The pipeline of the project. |
| `pipeline.jobs` | mapping | no | The jobs of the project, by name, at most 20. Keys: lowercase letters, digits and dashes, starting with a letter, at most 40 characters. |
| `pipeline.jobs.<name>` | mapping | yes | One job, named by its key. |
| `pipeline.jobs.<name>.run` | string or list of strings | yes | One shell command, or a list of shell commands run in order, from the root of the repository. |
| `pipeline.jobs.<name>.on` | list of merge_request, dev, main | yes | The events that start the job, at least one: merge_request, dev or main. |
| `pipeline.jobs.<name>.image` | string | no | The image the job runs in: python (the default), node or rust. It carries the toolchain of that stack. |
| `pipeline.catalogue` | mapping | no | The jobs of the platform catalogue the project uses, by name. |
| `pipeline.catalogue.<entry>` | mapping | yes | One CI entry of the catalogue, named by its key. |
| `pipeline.catalogue.<entry>.on` | list of merge_request, dev, main | yes | The events that start the catalogue job, at least one: merge_request, dev or main. |

## Example

```yaml
version: 2
databases:
  main:
    storage: 5Gi
    backups: true
services:
  api:
    type: web
    command: [uvicorn, api.main:app, --host, 0.0.0.0, --port, "8000"]
    port: 8000
    health: /health
    preview: /docs
    variables:
      LOG_LEVEL: info
      DATABASE_URL: {database: main, property: url}
    secrets: [STRIPE_KEY]
  mailer:
    type: worker
    command: [python, -m, mailer]
    replicas: 1
    resources: {cpu: 100m, memory: 256Mi}
environments:
  prod:
    deploy: auto
pipeline:
  jobs:
    unit-tests:
      run: uv run pytest
      on: [merge_request, dev, main]
  catalogue:
    security-scan:
      on: [merge_request, main]
```
