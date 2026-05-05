#!/usr/bin/env python3
from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REQUIRED_SECTIONS = ["## When to use", "## Steps", "## Verification"]
FORBIDDEN_QML_TOKENS = ["FloatingWindow", "hyprctl"]
DESTRUCTIVE_COMMANDS = ["poweroff", "reboot", "terminate-user", "hibernate", "suspend"]


def parse_frontmatter(text: str) -> dict[str, object]:
    if not text.startswith("---\n"):
        raise AssertionError("missing frontmatter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise AssertionError("unterminated frontmatter")
    raw = text[4:end]
    data: dict[str, object] = {}
    current_list: str | None = None
    for line in raw.splitlines():
        if not line.strip():
            continue
        if line.startswith("  - "):
            if current_list is None:
                raise AssertionError(f"list item without key: {line}")
            data.setdefault(current_list, [])
            assert isinstance(data[current_list], list)
            data[current_list].append(line[4:].strip())
            continue
        current_list = None
        if ":" not in line:
            raise AssertionError(f"bad frontmatter line: {line}")
        key, value = line.split(":", 1)
        key = key.strip()
        value = value.strip()
        if value:
            data[key] = value
        else:
            data[key] = []
            current_list = key
    return data


def validate_skill(path: Path) -> list[str]:
    rel = path.relative_to(ROOT)
    errors: list[str] = []
    text = path.read_text(encoding="utf-8")
    try:
        meta = parse_frontmatter(text)
    except AssertionError as exc:
        return [f"{rel}: {exc}"]

    for key in ["name", "description", "source_examples", "source_docs"]:
        if key not in meta or meta[key] in ("", []):
            errors.append(f"{rel}: missing frontmatter key {key}")

    if meta.get("name") != path.parent.name:
        errors.append(f"{rel}: frontmatter name must match directory")

    for section in REQUIRED_SECTIONS:
        if section not in text:
            errors.append(f"{rel}: missing section {section}")

    examples = meta.get("source_examples", [])
    if not isinstance(examples, list):
        errors.append(f"{rel}: source_examples must be a list")
    else:
        for example in examples:
            example_path = ROOT / example
            if not example_path.exists():
                errors.append(f"{rel}: missing source example {example}")

    docs = meta.get("source_docs", [])
    if not isinstance(docs, list) or not all(str(item).startswith("https://") for item in docs):
        errors.append(f"{rel}: source_docs must be https URLs")

    return errors


def validate_qml(path: Path) -> list[str]:
    rel = path.relative_to(ROOT)
    text = path.read_text(encoding="utf-8")
    errors: list[str] = []
    for token in FORBIDDEN_QML_TOKENS:
        if token in text:
            errors.append(f"{rel}: forbidden token {token}")
    for command in DESTRUCTIVE_COMMANDS:
        if re.search(rf"\b{re.escape(command)}\b", text):
            errors.append(f"{rel}: destructive command {command}")
    if "MouseArea" in text and "action-hitbox:" not in text and "mask: Region" not in text:
        errors.append(f"{rel}: MouseArea examples need action-hitbox markers unless passive mask-only OSD")
    if "Layout." in text and "import QtQuick.Layouts" not in text:
        errors.append(f"{rel}: uses Layout.* without importing QtQuick.Layouts")
    if "PanelWindow" in text and 'color: "transparent"' not in text:
        errors.append(f"{rel}: PanelWindow example should set transparent shell window color")
    return errors


def main() -> int:
    errors: list[str] = []
    skill_files = sorted((ROOT / "skills").glob("*/SKILL.md"))
    qml_files = sorted((ROOT / "examples" / "quickshell").glob("**/*.qml"))

    if len(skill_files) < 8:
        errors.append(f"expected at least 8 local skills, found {len(skill_files)}")
    if len(qml_files) < 8:
        errors.append(f"expected at least 8 QML examples, found {len(qml_files)}")

    for path in skill_files:
        errors.extend(validate_skill(path))
    for path in qml_files:
        errors.extend(validate_qml(path))

    index = (ROOT / "docs" / "skill-index.md").read_text(encoding="utf-8")
    for path in skill_files:
        if str(path.relative_to(ROOT)) not in index:
            errors.append(f"docs/skill-index.md: missing {path.relative_to(ROOT)}")

    sources = (ROOT / "docs" / "research-sources.md").read_text(encoding="utf-8")
    for required in ["PanelWindow", "PopupWindow", "SystemClock", "MouseArea", "BorderImage", "Process"]:
        if required not in sources:
            errors.append(f"docs/research-sources.md: missing source topic {required}")

    if errors:
        for error in errors:
            print(error)
        return 1
    print(f"validated {len(skill_files)} skills and {len(qml_files)} qml examples")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
