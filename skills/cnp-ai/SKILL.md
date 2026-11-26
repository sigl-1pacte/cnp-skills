---
name: cnp-ai
description: Use the AI gateway of CNP, 1pacte's platform, and its service agents, with the cnp CLI. Create an AI token (and accept its content notice), connect a coding agent such as Claude Code, OpenCode or Mistral Vibe to the gateway, allow or refuse non-EU models with cnp team ai, read the team's AI spend and budget with cnp ai usage, and manage service agents (cnp agent), with their levels on projects, monthly AI budget, tokens, stop, start, delete and replay their MCP sessions. Use when the user mentions the AI gateway, an AI token, ANTHROPIC_BASE_URL, OpenCode, Vibe, a model, budget_exceeded, AI spend, or a service agent on CNP.
---

# The AI gateway and service agents on CNP

The AI gateway gives a team's people and agents models paid from the team's **AI package**, with no subscription of their own. A **service agent** is an identity of the team, with its own levels on projects, AI budget and tokens, for automation that should not act as a person.

## Before you start

Follow the `cnp-cli` skill first: `cnp` installed, the user signed in, the team known. Then:

```sh
cnp team show          # the AI package: none, S, M or L, and what was spent of its envelope
cnp team ai            # whether the team's AI keys may reach non-EU models
```

With the AI package `none`, nobody can create an AI token: a manager changes it with `cnp team package --ai <package>` (see `cnp-projects`; get the user's yes, it changes the charge).

## What is sent is not private

Platform admins can read the content of AI calls (messages, files the agent reads, answers) until the cluster is destroyed. Non-EU models also send them outside the EU. Before creating a token, tell the user, and remind them that an agent that reads an `.env` file sends it.

## Create an AI token

```sh
cnp ai token create [--name <name>] [--expires-in-days <1-90>] [--team <team>]
```

The command prints the content notice and asks the user to accept it; refused, nothing is created (exit 1). Without a terminal it exits 2 and asks for `--yes`. **Let the user run it in their own terminal** and accept the notice themselves; pass `--yes` only on their word. The token (`sk-...`) is printed once, on stdout: never print it back, never write it into a repository. It lasts at most 90 days; revoke it with `cnp token list` then `cnp token revoke <id>`.

## Connect a coding agent

Have the user put the token in an environment variable themselves, then point the tool at the gateway, `https://ai.<instance domain>` (`https://ai.cnp.1pacte.tech`):

| Tool | Settings |
|---|---|
| Claude Code | `ANTHROPIC_BASE_URL=https://ai.cnp.1pacte.tech` (no `/v1`), `ANTHROPIC_AUTH_TOKEN=<token>` |
| OpenCode | an OpenAI-compatible provider in `opencode.json`: `baseURL` `https://ai.cnp.1pacte.tech/v1`, `apiKey` `{env:CNP_AI_TOKEN}` |
| Mistral Vibe | a provider in `.vibe/config.toml`: `api_base` `https://ai.cnp.1pacte.tech/v1`, `api_key_env_var = "CNP_AI_TOKEN"`, `api_style = "openai"` |

Reference the variable in the file, never the token. List what the token reaches:

```sh
curl -H "Authorization: Bearer $CNP_AI_TOKEN" https://ai.cnp.1pacte.tech/v1/models
```

Use the gateway's model names, not the providers'. Claude Code needs Anthropic's models: they appear only when the team allows non-EU models **and** the platform has an Anthropic key. Otherwise use OpenCode or Vibe on the European models. Step by step: <https://docs.cnp.1pacte.tech/how-to/connect-claude-code/>, <https://docs.cnp.1pacte.tech/how-to/connect-opencode/>, <https://docs.cnp.1pacte.tech/how-to/connect-mistral-vibe/>.

## EU or non-EU models

```sh
cnp team ai [<team>]                    # everyone reads it
cnp team ai [<team>] --allow-non-eu     # managers: also the non-EU models
cnp team ai [<team>] --eu-only          # managers: back to EU models only
```

EU-only, a token reaches only the Mistral models (`codestral`, `ministral`). `--allow-non-eu` sends the team's prompts outside the EU: get the manager's explicit yes.

## Spend and limits

```sh
cnp ai usage [--team <team>]   # this month, by person or agent and by model, and the refill date
```

| Answer | Meaning |
|---|---|
| `422` with `budget_exceeded` | the team's envelope, or the agent's budget, is spent until the 1st (00:00 UTC) or an upgrade of the AI package |
| `429` | a token makes at most 2 requests at once; wait for one to end |
| a model missing from `/v1/models` | the team is EU-only, or the platform has no key for that provider |

## Service agents

For a **manager** of the team. An agent acts only with the levels it is given, and its AI budget stays within the team's envelope.

```sh
cnp agent create <name> [--level <project>=<level>]... [--budget <euros>]
cnp agent list
cnp agent show <name>
cnp agent set-level <name> <project> <viewer|developer|maintainer|owner|none>
cnp agent stop <name>        # its tokens are refused at once
cnp agent start <name>
cnp agent delete <name>      # revokes its tokens and removes its levels
```

Give the lowest level that does the job, and confirm with the user before `delete`, before a level above `developer`, and before a budget.

```sh
cnp agent token create <name> [--name <token>] [--scope read|write] [--ai] [--expires-in-days <1-90>]
cnp agent token list <name>
cnp agent token revoke <name> <id>
```

The token is printed once, on stdout; with `--ai` the AI key is printed too, after the content notice (the same rule on `--yes`). Each AI key carries the agent's full monthly budget; the team's envelope caps the total. Prefer `--scope read` unless the agent must write.

What agents did through the MCP server, call by call:

```sh
cnp agent session list [--team <team>]   # yours, your team's as a manager
cnp agent session show <id>
```

## Common mistakes

| Mistake | Fix |
|---|---|
| Passing `--yes` to accept the content notice for the user | The user reads and accepts it |
| Writing the token into `opencode.json`, `config.toml` or a shell profile in a repository | Reference an environment variable |
| `ANTHROPIC_BASE_URL` ending in `/v1` | Claude Code adds `/v1/messages` itself: no `/v1` |
| Expecting Claude Code to work on an EU-only team | Allow non-EU models, or use OpenCode or Vibe |
| Retrying `budget_exceeded` | Nothing answers until the refill or an upgrade: `cnp ai usage` |
| A personal token for automation | A service agent with its own levels and token |
