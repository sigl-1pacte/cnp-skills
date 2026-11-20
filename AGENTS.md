# AGENTS.md

Instructions for coding agents working on this repository. Keep this file short: it is loaded in every session.

## What this repository is

Agent Skills for users of CNP, 1pacte's platform, published for any agent: one folder `skills/<name>/` per skill, with its `SKILL.md`, following the [Agent Skills specification](https://agentskills.io/specification). These skills are for the platform's users; the skills that help develop CNP itself live in the `cnp` repository, under `.agents/skills/`.

## Rules

- Follow [`CONTRIBUTING.md`](CONTRIBUTING.md): start a skill from `template/`, list it in `README.md`, keep its name equal to its folder.
- Agent agnostic: no file or frontmatter field specific to one agent, and no tool of one agent named in a skill (see *Agent agnostic* in `CONTRIBUTING.md`).
- Before you finish, run `uv run scripts/validate.py` and `uv run pytest`; both must pass.
- Never edit `skills/*/references/commands.md` or `configuration.md`: they are copies, made by `uv run scripts/sync_references.py --cnp ../cnp`.
- A skill only teaches commands the `cnp` CLI already has. Check a command in the `cnp` repository (`src/clis/cnp/`) before writing it into a skill; never invent a flag.
- Never commit to `main`. Commits: `type(scope): description`, in English.
- Python through uv only: `uv sync`, `uv run`, `uv add`.
- Work is tracked in Linear (workspace 1pacte, team CNP, project *AI CLI Skill*), through the `linear-1pacte` MCP server only.
