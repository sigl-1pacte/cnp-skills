---
name: cnp-sign-in
description: Add sign-in (OIDC, Keycloak) to an application on CNP, 1pacte's platform, and manage its users with the cnp CLI. Declare auth and its clients in cnp-config.yaml or with --with-sign-in, wire the OIDC_ISSUER, OIDC_CLIENT_ID, OIDC_CLIENT_SECRET and OIDC_REDIRECT_URI variables, write the login and callback of a SvelteKit server, a React app through its API, or a Python API that checks a bearer token, close registration, read the realms with cnp auth, and list, create, disable, enable, delete users or reset a forgotten password. Use when the user mentions sign-in, login, authentication, OIDC, Keycloak, a realm, users of their application, or a forgotten password on CNP.
---

# Sign-in for an application on CNP

A project declares sign-in in `cnp-config.yaml`. CNP gives each environment its own Keycloak realm, with its own users, and an OIDC client for each declared client. The services get the issuer, client ID, client secret and callback URL as variables; the secret never goes through Git.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. A **developer** declares sign-in and manages the users of `staging`; a **maintainer** also manages those of `prod`. Viewers do not see users.

Two rules to tell the user, and to follow in the code you write:

- **The e-mail is not verified** (`email_verified: false`; CNP sends no e-mail). Never grant anything because of an e-mail address.
- **The token carries no role.** It carries `sub`, the e-mail and the name. Keep roles in the application's own data, keyed by `sub`.

## Declare it

With the CLI, on a `web` service that is not React:

```sh
cnp service add <project> <service> --template <template> --type web --with-sign-in
cnp project create <project> --owner <username> --service <service> --template <template> --type web --with-sign-in
```

It writes the client `<service>-auth` (callback `/auth/callback`, `logout: /`) and the four variables, but not the service's code. By hand:

```yaml
auth:
  registration: true          # the default: anyone may create an account
  clients:
    app-auth:                 # at most 5 clients; each used by at least one variable
      services: [app]         # web services whose URLs are the callback hosts
      redirect: /auth/callback
      logout: /
services:
  app:
    type: web
    variables:
      OIDC_ISSUER: {auth: app-auth, property: issuer}
      OIDC_CLIENT_ID: {auth: app-auth, property: client-id}
      OIDC_CLIENT_SECRET: {auth: app-auth, property: client-secret}
      OIDC_REDIRECT_URI: {auth: app-auth, property: redirect-uri}
```

`redirect-uri` exists only when the client names one service. The first deployment of a release that declares `auth` creates the realm of that environment; `prod` and `staging` have separate realms, keys and users. Every field: [references/configuration.md](references/configuration.md).

```sh
cnp auth list <project>
cnp auth show <project> [--env staging]   # realm, clients, the month's sign-ins and their charge
```

Sign-in is charged to the team by use: 0.002 € per successful sign-in of a user, in any environment; registrations and password changes are free. It is shown, never invoiced: the line `Sign-in` of `cnp team show`.

## Write the code

The client is confidential: the secret stays on a server, never in a browser.

- **A server (SvelteKit, Python…)**: authorization code with PKCE and `state` in short-lived `httpOnly` cookies; build the callback URL from `OIDC_REDIRECT_URI`, never from the request (behind the platform's relay the request sees neither the public host nor `https`); keep the session server side, with an expiry.
- **React**: it is built once per release and cannot read the variables. Use a backend for frontend: declare the client on the React service with `redirect: /api/auth/callback`, give the variables to a `private` API behind its `/api/` relay, and list every path under `calls` (`/auth/login`, `/auth/callback`, `/auth/logout`, `/me`), else the relay answers 404. `--with-sign-in` is refused for React.
- **An API with a bearer token**: check the signature against `<issuer>/protocol/openid-connect/certs`, and `iss` and `aud` (the client ID). Access tokens live 5 minutes; a `staging` token is refused in `prod`.

Full examples to adapt: <https://docs.cnp.1pacte.tech/how-to/add-sign-in/>.

## Manage the users

Through CNP only: the team has no access to Keycloak. `prod` is the default environment; a user is found by e-mail.

```sh
cnp auth users list <project> [--env staging] [--search <text>]
cnp auth users show <project> <email>
cnp auth users create <project> <email> --first-name <first> --last-name <last>
cnp auth users reset-password <project> <email>
cnp auth users disable <project> <email>     # ends their sessions
cnp auth users enable <project> <email>
cnp auth users delete <project> <email>
```

- `create` and `reset-password` print a **temporary password**, once. It is a secret: do not run these for the user, or if you do, do not repeat the password; the user passes it on outside CNP. The person chooses a new one at the next sign-in. `reset-password` also unlocks a locked account.
- Users are personal data: show only what the question needs.
- `delete` asks to type the e-mail again; confirm with the user and pass `--yes` only on their word. In `prod`, get their yes before any write.
- `registration: false` closes self-registration at the next deployment; the team then creates accounts.

A rollback, a stop, or a release that drops `auth` keeps the users. Removing `staging` deletes its realm and users.

## Common mistakes

| Mistake | Fix |
|---|---|
| Trusting `email` or `email_verified` | Key everything by `sub`; the e-mail is not verified |
| Roles expected in the token | Keep roles in the application's data |
| Building the callback from the request | Use `OIDC_REDIRECT_URI` |
| The client secret in a React bundle | A backend for frontend behind `/api/` |
| A relayed path missing from `calls` | List every `/api/` path the browser reaches |
| Editing users in Keycloak | `cnp auth users …` |
| Reading a temporary password back to the user in chat | Let the user run the command and pass it on |
