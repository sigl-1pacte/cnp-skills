import shutil
from pathlib import Path

import pytest

from validate import validate

REPO = Path(__file__).resolve().parent.parent


def make_repo(tmp_path: Path, skills: dict[str, str], readme_rows: list[str] | None = None) -> Path:
    """A repository with the given skills (name -> SKILL.md text), listed in the README by default."""
    names = sorted(skills)
    for name, text in skills.items():
        (tmp_path / "skills" / name).mkdir(parents=True)
        (tmp_path / "skills" / name / "SKILL.md").write_text(text)
    rows = readme_rows if readme_rows is not None else [f"| [`{n}`](skills/{n}/) | x |" for n in names]
    (tmp_path / "README.md").write_text("## Skills\n\n| Skill | What |\n|---|---|\n" + "\n".join(rows) + "\n")
    return tmp_path


def skill(name="cnp-cli", description="Use the cnp CLI.", extra="", body="# Title\n"):
    return f"---\nname: {name}\ndescription: {description}\n{extra}---\n\n{body}"


def test_the_repository_itself_is_valid():
    assert validate(REPO) == []


def test_the_template_is_a_valid_skill_once_copied(tmp_path):
    text = (REPO / "template" / "SKILL.md").read_text()
    root = make_repo(tmp_path, {"cnp-skill-name": text})
    assert validate(root) == []


def test_a_valid_skill_passes(tmp_path):
    root = make_repo(tmp_path, {"cnp-cli": skill(extra="license: Apache-2.0\nmetadata:\n  version: \"1.0\"\n")})
    assert validate(root) == []


@pytest.mark.parametrize(
    ("text", "message"),
    [
        ("# no frontmatter\n", "does not start with a YAML frontmatter"),
        ("---\nname: cnp-cli\n", "not closed"),
        (skill(name="other"), "does not match its folder"),
        (skill(description='""'), "missing or empty 'description'"),
        (skill(description="x" * 1025), "longer than 1024"),
        (skill(extra="model: opus\n"), "unknown frontmatter field 'model'"),
        (skill(extra="metadata:\n  version: 1.0\n"), "'metadata' must map strings to strings"),
        (skill(extra="compatibility: " + "x" * 501 + "\n"), "'compatibility'"),
        (skill(body="line\n" * 501), "longer than 500 lines"),
        (skill(body="[ref](references/missing.md)\n"), "missing file"),
        (skill(body="[up](../../README.md)\n"), "leaves the skill's folder"),
    ],
)
def test_an_invalid_skill_is_reported(tmp_path, text, message):
    errors = validate(make_repo(tmp_path, {"cnp-cli": text}))
    assert any(message in e for e in errors), errors


@pytest.mark.parametrize("name", ["CNP-cli", "cnp--cli", "-cnp", "cnp_cli", "x" * 65])
def test_an_invalid_name_is_reported(tmp_path, name):
    errors = validate(make_repo(tmp_path, {name: skill(name=name)}))
    assert any("'name'" in e for e in errors), errors


def test_urls_and_existing_references_are_accepted(tmp_path):
    root = make_repo(tmp_path, {"cnp-cli": skill(body="[spec](https://agentskills.io) [r](references/a.md) [s](#steps)\n")})
    (root / "skills" / "cnp-cli" / "references").mkdir()
    (root / "skills" / "cnp-cli" / "references" / "a.md").write_text("a")
    assert validate(root) == []


def test_a_skill_missing_from_the_readme_is_reported(tmp_path):
    errors = validate(make_repo(tmp_path, {"cnp-cli": skill()}, readme_rows=[]))
    assert any("does not list skill 'cnp-cli'" in e for e in errors), errors


def test_a_readme_row_without_a_folder_is_reported(tmp_path):
    errors = validate(make_repo(tmp_path, {}, readme_rows=["| [`cnp-gone`](skills/cnp-gone/) | x |"]))
    assert any("'cnp-gone', which has no folder" in e for e in errors), errors


def test_a_folder_without_skill_md_is_reported(tmp_path):
    root = make_repo(tmp_path, {})
    (root / "skills" / "cnp-empty").mkdir(parents=True)
    shutil.copy(REPO / "README.md", root / "README.md")
    errors = validate(root)
    assert "skills/cnp-empty: no SKILL.md" in errors
