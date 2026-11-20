"""Check every skill of the repository against the Agent Skills specification and the repository's rules.

Specification: https://agentskills.io/specification. Rules of the repository: CONTRIBUTING.md.
Run: uv run scripts/validate.py [repository root]. Exit code 1 and one line per error when a check fails.
"""

from __future__ import annotations

import re
import sys
from pathlib import Path

import yaml

NAME_PATTERN = re.compile(r"^[a-z0-9]+(-[a-z0-9]+)*$")
NAME_MAX = 64
DESCRIPTION_MAX = 1024
COMPATIBILITY_MAX = 500
BODY_MAX_LINES = 500
KNOWN_FIELDS = {"name", "description", "license", "compatibility", "metadata", "allowed-tools"}
# A README row of the Skills table: | [`<name>`](skills/<name>/) | ... |
README_ROW = re.compile(r"^\|\s*\[`([^`]+)`\]\(skills/([^)/]+)/?\)\s*\|", re.MULTILINE)
# Markdown links and images with a relative target; anchors and URLs are skipped.
LINK = re.compile(r"!?\[[^\]]*\]\(([^)\s]+)\)")


def split_frontmatter(text: str) -> tuple[dict | None, str, str | None]:
    """Return (frontmatter, body, error)."""
    if not text.startswith("---\n"):
        return None, text, "SKILL.md does not start with a YAML frontmatter (---)"
    end = text.find("\n---\n", 4)
    if end == -1:
        return None, text, "the frontmatter is not closed by a --- line"
    try:
        data = yaml.safe_load(text[4:end])
    except yaml.YAMLError as error:
        return None, text, f"the frontmatter is not valid YAML: {error}"
    if not isinstance(data, dict):
        return None, text, "the frontmatter is not a mapping"
    return data, text[end + 5 :], None


def check_frontmatter(data: dict, folder: str) -> list[str]:
    errors = []
    for field in sorted(set(data) - KNOWN_FIELDS):
        errors.append(f"unknown frontmatter field {field!r} (allowed: {', '.join(sorted(KNOWN_FIELDS))})")

    name = data.get("name")
    if not isinstance(name, str) or not name:
        errors.append("missing or empty 'name'")
    else:
        if len(name) > NAME_MAX:
            errors.append(f"'name' is longer than {NAME_MAX} characters")
        if not NAME_PATTERN.match(name):
            errors.append(f"'name' {name!r} must be lowercase letters, digits and single hyphens")
        if name != folder:
            errors.append(f"'name' {name!r} does not match its folder {folder!r}")

    description = data.get("description")
    if not isinstance(description, str) or not description.strip():
        errors.append("missing or empty 'description'")
    elif len(description) > DESCRIPTION_MAX:
        errors.append(f"'description' is longer than {DESCRIPTION_MAX} characters ({len(description)})")

    compatibility = data.get("compatibility")
    if compatibility is not None and (not isinstance(compatibility, str) or not 1 <= len(compatibility) <= COMPATIBILITY_MAX):
        errors.append(f"'compatibility' must be a string of 1 to {COMPATIBILITY_MAX} characters")

    metadata = data.get("metadata")
    if metadata is not None and (
        not isinstance(metadata, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in metadata.items())
    ):
        errors.append("'metadata' must map strings to strings (quote numbers such as version: \"1.0\")")

    for field in ("license", "allowed-tools"):
        if field in data and not isinstance(data[field], str):
            errors.append(f"{field!r} must be a string")
    return errors


def check_links(body: str, skill_dir: Path) -> list[str]:
    errors = []
    for target in LINK.findall(body):
        if re.match(r"^[a-z][a-z0-9+.-]*:", target) or target.startswith("#"):
            continue
        path = target.split("#", 1)[0]
        resolved = (skill_dir / path).resolve()
        if not resolved.is_relative_to(skill_dir.resolve()):
            errors.append(f"link {target!r} leaves the skill's folder")
        elif not resolved.exists():
            errors.append(f"link {target!r} points to a missing file")
    return errors


def check_skill(skill_dir: Path) -> list[str]:
    skill_md = skill_dir / "SKILL.md"
    if not skill_md.is_file():
        return ["no SKILL.md"]
    data, body, error = split_frontmatter(skill_md.read_text(encoding="utf-8"))
    if error:
        return [error]
    errors = check_frontmatter(data, skill_dir.name)
    if len(body.splitlines()) > BODY_MAX_LINES:
        errors.append(f"the body is longer than {BODY_MAX_LINES} lines: move material into references/")
    errors += check_links(body, skill_dir)
    return errors


def skill_folders(root: Path) -> list[Path]:
    skills = root / "skills"
    if not skills.is_dir():
        return []
    return sorted(p for p in skills.iterdir() if p.is_dir() and not p.name.startswith("."))


def check_readme(root: Path, names: list[str]) -> list[str]:
    try:
        text = (root / "README.md").read_text(encoding="utf-8")
    except OSError as error:
        return [f"cannot read README.md: {error}"]
    errors = []
    rows = README_ROW.findall(text)
    for label, folder in rows:
        if label != folder:
            errors.append(f"README.md row {label!r} links to skills/{folder}/")
    listed = {folder for _, folder in rows}
    for name in sorted(set(names) - listed):
        errors.append(f"README.md does not list skill {name!r} in its Skills table")
    for name in sorted(listed - set(names)):
        errors.append(f"README.md lists {name!r}, which has no folder in skills/")
    return errors


def validate(root: Path) -> list[str]:
    errors = []
    folders = skill_folders(root)
    for folder in folders:
        errors += [f"skills/{folder.name}: {e}" for e in check_skill(folder)]
    names = [f.name for f in folders]
    errors += check_readme(root, names)
    return errors


def main(argv: list[str]) -> int:
    root = Path(argv[1]) if len(argv) > 1 else Path(__file__).resolve().parent.parent
    errors = validate(root)
    for error in errors:
        print(error, file=sys.stderr)
    if errors:
        return 1
    print(f"{len(skill_folders(root))} skill(s) valid")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
