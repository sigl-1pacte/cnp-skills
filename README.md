# cnp_skills

Agent Skills for **CNP**, 1pacte's cloud-native platform. Each skill teaches a coding agent (Claude Code, Codex, OpenCode, Cursor…) one part of the platform, starting with the `cnp` CLI, so that you can ask your agent to act on CNP with your own rights.

The skills follow the [Agent Skills](https://agentskills.io/specification) standard: one folder per skill under [`skills/`](skills/), each with a `SKILL.md`.

## Skills

| Skill | What it teaches |
|---|---|
| [`cnp-cli`](skills/cnp-cli/) | The base of the others: install, sign in, choose the team, read the state, follow operations, exit codes, the safety rules |
| [`cnp-databases`](skills/cnp-databases/) | PostgreSQL databases: declare, wire, migrate, reset `staging`, back up and restore `prod`, delete |
| [`cnp-deploy`](skills/cnp-deploy/) | Releases from commits, the pipeline, `staging` and promotion, deploy by hand, roll back, secrets, public URLs |
| [`cnp-projects`](skills/cnp-projects/) | Create projects, add services from templates, service types, `cnp-config.yaml`, members and levels, packages, delete and restore |
| [`cnp-troubleshoot`](skills/cnp-troubleshoot/) | Diagnose failed operations, missing releases, blocked or down environments, refusals; logs and audit |

Install `cnp-cli` with any of the others: each one starts from it.

## Install

The repository holds only standard skill folders, with no file specific to an agent: any agent that reads Agent Skills can use them.

### With the `skills` CLI

[`skills`](https://github.com/vercel-labs/skills) (Node.js 22.20 or later) installs them in the right folder for your agent (Claude Code, Codex, OpenCode, Cursor, Copilot, Gemini CLI and many more), and detects which agents you have:

```sh
npx skills add https://gitlab.cri.epita.fr/ing/majeures/sigl/1pacte/cnp/cnp_skills.git --list   # see the skills
npx skills add https://gitlab.cri.epita.fr/ing/majeures/sigl/1pacte/cnp/cnp_skills.git -g       # install them for your user
npx skills update                                                                              # get new versions
```

Add `-a <agent>` to choose the agent and `-s <skill>` to choose skills; without `-g`, they are installed in the current project.

### By hand

Clone the repository and link (or copy) a skill's folder into the skills folder your agent reads, as its documentation says:

```sh
git clone https://gitlab.cri.epita.fr/ing/majeures/sigl/1pacte/cnp/cnp_skills.git
ln -s "$PWD/cnp_skills/skills/<skill>" <your agent's skills folder>/<skill>
```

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
