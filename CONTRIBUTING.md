# Contributing

## Adding a skill

1. Pick a name: lowercase letters, digits and single hyphens, at most 64 characters, prefixed `cnp-` (`cnp-cli`, `cnp-releases`). The name is also the folder's name.
2. Copy the template: `cp -r template skills/<name>`, then set `name` and `description` in `skills/<name>/SKILL.md`.
3. Write the skill (see *Writing a skill* below).
4. List it in [`README.md`](README.md): one row of the *Skills* table, linking `skills/<name>/`.
5. Run the checks: `uv run scripts/validate.py` and `uv run pytest`. The CI runs both.

Removing or renaming a skill: change its folder and its README row in the same merge request.

## Agent agnostic

The skills are for every agent that reads Agent Skills, not for one tool:

- The repository holds no file specific to an agent (no plugin manifest, no `.claude/`, `.codex/` or `.cursor/` folder): `skills/` is the only source, and the [`skills` CLI](https://github.com/vercel-labs/skills) installs from it for each agent.
- A skill uses only the frontmatter fields of the standard; the validator refuses the others (`model`, `disable-model-invocation`…).
- Its body names no tool of one agent (*use the Bash tool*, *TodoWrite*): it says what to do (*run*, *read the file*), and each agent maps it to its own tools.
- `allowed-tools` is experimental and read differently by each agent: leave it out.

`CLAUDE.md` is the only exception, for contributors: it imports `AGENTS.md`, which Claude Code does not read by itself.

## Writing a skill

The rules are those of the [Agent Skills specification](https://agentskills.io/specification); the validator enforces the ones it can.

- **Frontmatter.** `name` and `description` are required. Optional: `license`, `compatibility` (at most 500 characters), `metadata` (string to string); the standard also has `allowed-tools`, which we leave out (see *Agent agnostic*). No other field: a field one agent knows and another does not makes the skill behave differently between them.
- **Description.** At most 1024 characters. It is all an agent reads before choosing the skill: say what the skill does and when to use it, with the words a user would type (`cnp`, *deploy*, *release*, *logs*…).
- **Body.** Under 500 lines. The steps to follow, examples with their expected output, the mistakes to avoid.
- **Progressive disclosure.** Move long material into the skill's own folders, linked from `SKILL.md` by a relative path, one level deep:
  - `references/`: documentation the agent reads when it needs it (a command reference, `cnp-config.yaml` fields);
  - `scripts/`: code the agent runs, self-contained, with clear error messages;
  - `assets/`: templates and data files.
- **Only what the CLI does.** A skill drives existing `cnp` commands with the user's rights. It never asks for a secret value in the conversation and never works around a confirmation.
- **In step with the CLI.** A skill names the commands and flags of a released `cnp` version, and points to `cnp <command> --help` as the truth. When a command changes in [`cnp`](https://gitlab.cri.epita.fr/ing/majeures/sigl/1pacte/cnp/cnp), update the skill that uses it.
- **Don't copy the documentation.** A skill gives an agent the method (which commands, in which order, what to check, what never to do) and links the user documentation, <https://docs.cnp.1pacte.tech/>, for the rest.

## Generated references

The command reference and the `cnp-config.yaml` reference are generated from the code in `cnp` (`src/apps/docs/content/reference/`). `scripts/sync_references.py` copies them into the skills' `references/` (`commands.md`, `configuration.md`), with their links made absolute on the documentation site. Never edit a copy: run the script against an up-to-date checkout of `cnp`, and commit the result.

```sh
uv run scripts/sync_references.py --cnp ../cnp          # update the copies
uv run scripts/sync_references.py --cnp ../cnp --check  # exit 1 if a copy is out of date
```

To give a skill a reference, add it to `SOURCES` in the script.
- **English**, short sentences, the same term for the same thing.

## Git

- Never commit to `main`. Branch `<type>/<short-description>` from `main` (`feat/cnp-cli-skill`, `fix/cnp-cli-release-flags`) and merge through a merge request whose pipeline passes.
- Commits: `type(scope): description`, in English; the scope is the skill's name, or `repo` for the rest (`feat(cnp-cli): add the release workflow`).
- The merge request names its Linear issues: `Closes CNP-<n>` or `Part of CNP-<n>`.
- GitHub ([`sigl-1pacte/cnp-skills`](https://github.com/sigl-1pacte/cnp-skills)) is a public, read-only mirror: the job `mirror` force-pushes `main` there after `validate` passes. Never push to it or merge there; whatever reaches `main` here is public within minutes, so nothing private goes into this repository.

## Python

Always through [uv](https://docs.astral.sh/uv/): `uv sync`, `uv run <tool>`, `uv add <package>`. Never `pip install` or a hand-made virtual environment.
