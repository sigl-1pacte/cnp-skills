# cnp_skills

Agent Skills for **CNP**, 1pacte's cloud-native platform. Each skill teaches a coding agent (Claude Code, Codex, OpenCode, Cursor…) one part of the platform, starting with the `cnp` CLI, so that you can ask your agent to act on CNP with your own rights.

The skills follow the [Agent Skills](https://agentskills.io/specification) standard: one folder per skill under [`skills/`](skills/), each with a `SKILL.md`.

## Skills

| Skill | What it teaches |
|---|---|
| [`cnp-cli`](skills/cnp-cli/) | The base of the others: install, sign in, choose the team, read the state, follow operations, exit codes, the safety rules |
| [`cnp-databases`](skills/cnp-databases/) | PostgreSQL databases: declare, wire over TLS, migrate, high availability, reset `staging`, back up and restore `prod`, delete |
| [`cnp-deploy`](skills/cnp-deploy/) | Releases from commits, the pipeline, `staging` and promotion, deploy by hand, roll back, secrets, public URLs |
| [`cnp-projects`](skills/cnp-projects/) | Create projects on a cloud (`private` or `ovh`), add services from templates, service types, `cnp-config.yaml` (`ha`, `observability`), members and levels, packages per cloud, delete and restore |
| [`cnp-sign-in`](skills/cnp-sign-in/) | Sign-in for an application: declare `auth` and its OIDC clients, wire the variables, write the login, manage the users of each environment |
| [`cnp-ai`](skills/cnp-ai/) | The AI gateway: AI tokens, connecting Claude Code, OpenCode or Mistral Vibe, EU or non-EU models, spend and budget; service agents, their levels, tokens and sessions |
| [`cnp-troubleshoot`](skills/cnp-troubleshoot/) | Diagnose failed operations, missing releases, blocked or down environments, refusals; logs and audit |

Install `cnp-cli` with any of the others: each one starts from it.

## Install

The skills are public on GitHub, [`sigl-1pacte/cnp-skills`](https://github.com/sigl-1pacte/cnp-skills): anyone installs them, with no EPITA account and no Git credentials. That repository is a read-only mirror of this one's `main`, pushed by the CI on every merge; contribute here, on the school's GitLab.

The repository holds only standard skill folders, with no file specific to an agent: any agent that reads Agent Skills can use them. The skills drive the `cnp` CLI, so using them still needs a CNP account; installing them does not.

### With the `skills` CLI

[`skills`](https://github.com/vercel-labs/skills) (Node.js 22.20 or later) installs them in the right folder for your agent (Claude Code, Codex, OpenCode, Cursor, Copilot, Gemini CLI and many more), and detects which agents you have:

```sh
npx skills add sigl-1pacte/cnp-skills --list   # see the skills
npx skills add sigl-1pacte/cnp-skills -g       # install them all for your user
npx skills add sigl-1pacte/cnp-skills -g -s cnp-cli cnp-deploy      # only some (keep cnp-cli)
npx skills update                              # get new versions
```

Add `-a <agent>` to choose the agent (`-a claude-code`, `-a codex`…); without `-g`, they are installed in the current project.

### Without Node.js

Clone the mirror and link (or copy) each skill's folder into the skills folder your agent reads, as its documentation says; `git pull` then updates the linked skills:

```sh
git clone https://github.com/sigl-1pacte/cnp-skills.git ~/.local/share/cnp-skills
for s in ~/.local/share/cnp-skills/skills/*/; do ln -s "$s" <your agent's skills folder>/; done
```

Or download [the archive of `main`](https://github.com/sigl-1pacte/cnp-skills/archive/refs/heads/main.zip) and copy the folders under `skills/`.

### From the school's GitLab

Members of the project can install from the source instead, with their GitLab credentials: `npx skills add git@gitlab.cri.epita.fr:ing/majeures/sigl/1pacte/cnp/cnp_skills.git -g`.

## Repository layout

```text
skills/<name>/SKILL.md       one skill; optional scripts/, references/, assets/
template/SKILL.md            copy it to start a skill
scripts/validate.py          checks every skill against the standard and this repository's rules (run by the CI)
scripts/sync_references.py   copies the generated CLI and configuration references of cnp into the skills
tests/                       tests of the scripts
```

## Contributing

See [`CONTRIBUTING.md`](CONTRIBUTING.md). In short: start from [`template/`](template/), keep the skill's name equal to its folder, list it in this README (a row `` | [`<name>`](skills/<name>/) | … | ``), then run `uv run scripts/validate.py`.

The work is tracked in Linear, project [AI CLI Skill](https://linear.app/1pacte/project/ai-cli-skill-2c6776b09c97) of the CNP team.
