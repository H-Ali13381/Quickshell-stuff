# Agent Contract

This project is intended for AI agents and subagents. Agents must obey these constraints.

## Inputs

Agents may consume:

- JSON widget specs in `samples/` or future `contracts/` directories;
- local docs in `docs/`;
- generated artifacts under an explicit `--out` path.

## Outputs

Agents may write only under the chosen project output path unless explicitly asked to edit source files.

During sandbox generation, agents must not write to:

- `~/.config/quickshell`
- `~/.config/eww`
- `~/.config/ags`
- `~/.config/fabric`

## Validation claims

An agent may claim static generation success only when:

- `manifest.json` exists;
- the manifest records `qml_path` and `qml_sha256`;
- `shell.qml` uses `PanelWindow`;
- `shell.qml` does not use `FloatingWindow`;
- `shell.qml` does not contain `hyprctl`;
- live config writes are recorded as false.

An agent may claim runtime visual success only after bounded launch, screenshot capture, surface localization, and review artifacts exist under `--out`.

An agent may claim a control is functional only when both the contract and the generated same artifact contain a real binding/action for that control. Decorative controls must be labelled decorative.
