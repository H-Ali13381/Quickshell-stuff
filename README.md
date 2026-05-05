# linux-widgets

A small, reproducible widget laboratory for the linux-ricing workflow.

This project deliberately starts narrow: one render engine, one sandbox target, one same-artifact validation loop. The goal is to grow from trivial widgets into game-menu-quality desktop UI that an AI agent or subagent system can generate, test, review, and eventually promote safely.

## Renderer choice

First renderer: Quickshell.

Why:

- The current desktop is KDE on Wayland, and Quickshell is the best first-class fit for KDE/Wayland shell chrome.
- The linux-ricing skill already established a rule: evaluate Quickshell before EWW on KDE Wayland.
- Quickshell can render shell surfaces with `PanelWindow`, avoiding the titlebar/app-window drift caused by ordinary floating windows.
- QML gives us real state, timers, hover/pressed interaction states, layout, and image assets without inventing a browser overlay.

Hard rules for this lab:

- Sandbox first. Never write to `~/.config/quickshell` from this project until a later explicit promotion milestone exists.
- Shell surfaces use `PanelWindow`, not `FloatingWindow`.
- No `hyprctl` in KDE paths.
- Visual and functional claims must name the same generated artifact path and SHA-256.
- A dynamic widget cannot be a static placeholder. A clock must contain live time machinery in the generated QML.
- Clickable controls need explicit per-control hitboxes and hover/pressed feedback.

## Quick start

Generate the first trivial sandbox widget:

```bash
cd /home/neos/Documents/SideProjects/linux-widgets
make render
```

Run tests and inventory checks:

```bash
make validate
```

Useful Makefile shortcuts:

```bash
make help                 # list commands and configurable variables
make smoke                # validate + render without launching UI
make show-manifest        # render and pretty-print the generated manifest
make launch-sample        # render and launch the generated sandbox QML in foreground
make launch-corner-card   # launch the standalone corner-card example in foreground
make launch-popup-menu    # launch the standalone popup-menu example in foreground
make launch-status-osd    # launch the standalone passive OSD example in foreground
```

Manual launch targets run in the foreground and can be stopped with Ctrl-C. They point Quickshell at sandbox/example QML and do not write to `~/.config/quickshell`. Generation remains safe on its own.

## Current milestone

Milestone 0: static sandbox proof.

Inputs:

- a JSON widget spec under `samples/`

Outputs:

- `out/<run>/sandbox/quickshell/shell.qml`
- `out/<run>/sandbox/quickshell/manifest.json`

Validation:

- generated QML uses `PanelWindow`;
- generated QML does not use `FloatingWindow`;
- generated QML does not contain `hyprctl`;
- system-time widgets contain `Timer`, `new Date()`, and `Qt.formatDateTime(...)`;
- generated artifact path and SHA-256 are recorded in the manifest;
- no live config writes occur.

## Knowledge library

Research ingestion now lives alongside the renderer:

- `docs/research-sources.md`: distilled Quickshell/Qt source notes and repo-specific rules.
- `docs/skill-index.md`: map from task/UI element to project-local skill and example.
- `skills/<name>/SKILL.md`: project-local skills to read before editing a matching widget element.
- `examples/quickshell/`: standalone and component QML patterns for panels, clocks, buttons, meters, popups, process actions, layouts, and 9-slice frames.

These are static reference artifacts. They are deliberately not installed into `~/.config/quickshell`.

## Next milestones

1. Add component model synthesis: `HudRoot`, `PanelFrame`, `GameButton`, `ClockLabel`, `StatusMeter`, `PowerGlyph`.
2. Add asset bundle generation for ornate 9-slice / tiled borders.
3. Add bounded runtime launch and screenshot capture under `out/<run>/screenshots/`.
4. Add same-artifact visual/function review HTML.
5. Only after those gates are green, design live promotion/rollback manifests.
