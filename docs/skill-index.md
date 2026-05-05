# Project-local Skill Index

These are local skills for agents working inside `/home/neos/Documents/SideProjects/linux-widgets`.
They are not globally installed Hermes skills. Load them by reading `skills/<name>/SKILL.md` before editing related examples, renderer output, or validation contracts.

## Load-order rule

When a widget task mentions one of the triggers below, read the matching skill first, then read the referenced example file.
If multiple skills apply, read all of them. `quickshell-panel-window` is foundational for every standalone shell surface.

| Task / UI element | Load skill | Reference example |
| --- | --- | --- |
| Corner card, HUD panel, top/bottom/side bar, shell surface geometry | `skills/quickshell-panel-window/SKILL.md` | `examples/quickshell/standalone/panel-corner-card.qml` |
| Live clock, time/date label, ticking label | `skills/quickshell-clock-label/SKILL.md` | `examples/quickshell/components/SystemClockLabel.qml` |
| Clickable button, gothic menu button, command button visual states | `skills/quickshell-game-button/SKILL.md` | `examples/quickshell/components/GameButton.qml` |
| Volume/health/progress/resource meter, temporary OSD | `skills/quickshell-status-meter/SKILL.md` | `examples/quickshell/components/StatusMeter.qml`, `examples/quickshell/standalone/status-osd.qml` |
| Popup menu, flyout, tooltip-like panel, anchored menu | `skills/quickshell-popup-menu/SKILL.md` | `examples/quickshell/standalone/popup-menu-panel.qml` |
| Running a command from QML or binding a button to a process | `skills/quickshell-process-action/SKILL.md` | `examples/quickshell/components/ProcessAction.qml` |
| Thorn/parchment/worn-metal frame, ornate scalable border | `skills/quickshell-nine-slice-frame/SKILL.md` | `examples/quickshell/components/NineSliceFrame.qml` |
| Multi-button grid, horizontal/vertical rows, responsive layout | `skills/quickshell-layouts/SKILL.md` | `examples/quickshell/standalone/popup-menu-panel.qml` |

## Validation contract for local skills

Each local skill must have:

- YAML frontmatter with `name`, `description`, `source_examples`, and `source_docs`.
- A `When to use` section.
- A `Steps` section with concrete implementation rules.
- A `Verification` section naming static checks.
- At least one local example path that exists.
- Source links in `docs/research-sources.md` or in the skill frontmatter.

Run:

```bash
python3 -m unittest discover -s tests -v
```

The `test_knowledge_inventory.py` suite checks the inventory and blocks stale example links.
