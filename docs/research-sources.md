# Quickshell / Qt Widget Research Notes

This is the project-local knowledge base for hard widget work. It distills external docs and official examples into safe patterns that can be copied into generated sandbox artifacts.

Research date: 2026-05-05
Primary target: KDE Wayland, sandbox-first Quickshell renderer.

## Source inventory

| Source | URL / commit | Useful patterns extracted | Local artifacts |
| --- | --- | --- | --- |
| Quickshell `PanelWindow` type docs | https://quickshell.org/docs/v0.3.0/types/Quickshell/PanelWindow/ | Edge anchoring, margins, `exclusiveZone`, transparent shell surfaces, focus defaults. | `examples/quickshell/standalone/panel-corner-card.qml`, `skills/quickshell-panel-window/SKILL.md` |
| Quickshell `PopupWindow` type docs | https://quickshell.org/docs/v0.3.0/types/Quickshell/PopupWindow/ | Popups anchored to a parent window via `anchor.window` and `anchor.rect`; `visible` does nothing until the anchor is valid; `grabFocus` dismisses outside-click popups. | `examples/quickshell/standalone/popup-menu-panel.qml`, `skills/quickshell-popup-menu/SKILL.md` |
| Quickshell `SystemClock` type docs | https://quickshell.org/docs/v0.3.0/types/Quickshell/SystemClock/ | Prefer `SystemClock.date` and `Qt.formatDateTime(clock.date, ...)` over constructing ad-hoc dates; use `precision` for update cadence. | `examples/quickshell/components/SystemClockLabel.qml`, `skills/quickshell-clock-label/SKILL.md` |
| Quickshell `Process` type docs | https://quickshell.org/docs/v0.3.0/types/Quickshell.Io/Process/ | Commands are argv lists, not shell strings; `running` starts/kills managed processes; `startDetached()` survives Quickshell reload/quit. | `examples/quickshell/components/ProcessAction.qml`, `skills/quickshell-process-action/SKILL.md` |
| Quickshell official examples | https://git.outfoxxed.me/quickshell/quickshell-examples.git @ `c6d1236efe265ae34e8c78a27ee9e196ea19d895` | `ShellRoot` + `Variants` per screen, `LazyLoader` for temporary overlays, empty `Region {}` masks for click-through OSDs, `PwObjectTracker` for PipeWire state, explicit `MouseArea` hitboxes. | `examples/quickshell/standalone/status-osd.qml`, several skills below |
| Qt Quick `MouseArea` docs | https://doc.qt.io/qt-6/qml-qtquick-mousearea.html | `MouseArea` is an invisible input proxy; set `hoverEnabled: true` when hover state must update without a button press; use `pressed` / `containsMouse` for visual state. | `examples/quickshell/components/GameButton.qml`, `skills/quickshell-game-button/SKILL.md` |
| Qt Quick `TapHandler` docs | https://doc.qt.io/qt-6/qml-qtquick-taphandler.html | Pointer handler alternative for simple taps/clicks; useful later for touch-friendly panels, but `MouseArea` stays the first implementation target because current validation expects it. | Not implemented yet; planned skill candidate. |
| Qt Quick `BorderImage` docs | https://doc.qt.io/qt-6/qml-qtquick-borderimage.html | 9-slice image borders keep corners unscaled and stretch/tile sides/middle; ideal for thorn/parchment/worn-metal frames. | `examples/quickshell/components/NineSliceFrame.qml`, `skills/quickshell-nine-slice-frame/SKILL.md` |
| Qt Quick states docs | https://doc.qt.io/qt-6/qtquick-statesanimations-states.html | Model explicit UI states with `State` + `PropertyChanges`; do not merely describe hover/pressed/active/disabled states in prose. | `examples/quickshell/components/GameButton.qml` |
| Qt Quick Layouts overview | https://doc.qt.io/qt-6/qtquicklayouts-overview.html | Use `RowLayout`, `ColumnLayout`, `GridLayout`, `Layout.fillWidth`, and spacing constraints for resizable widgets. | `examples/quickshell/standalone/popup-menu-panel.qml`, `skills/quickshell-layouts/SKILL.md` |
| Qt QML `Timer` docs | https://doc.qt.io/qt-6/qml-qtqml-timer.html | Repeating timers use `interval`, `repeat`, `running`, `onTriggered`; useful for temporary overlays and non-clock polling. | `examples/quickshell/standalone/status-osd.qml`, `skills/quickshell-status-meter/SKILL.md` |

## Actionable rules for this repo

1. Use `PanelWindow` for shell widgets. Keep `FloatingWindow` out of the KDE/Wayland sandbox path.
2. Anchors define shell-window geometry. Do not attach both opposite anchors unless the widget is intended to span that dimension.
3. Use `margins` only on anchored edges.
4. Use `exclusionMode: ExclusionMode.Ignore` or `exclusiveZone: 0` for overlays/cards that should not reserve screen space.
5. Use `color: "transparent"` on the shell window and render the visible card/frame in child items.
6. Use `mask: Region {}` only for passive overlays that should let all clicks pass through. Do not use it on interactive menus/buttons.
7. Use `MouseArea { anchors.fill: parent; hoverEnabled: true }` for first-pass interactive controls so validation can prove hitboxes, hover, and pressed states exist.
8. A dynamic clock should use Quickshell `SystemClock` when available. `Timer` + `new Date()` remains a fallback for pure Qt/QML snippets.
9. Commands must be argv arrays (`["playerctl", "play-pause"]`), not shell strings. Avoid `sh -c` unless a later security contract explicitly permits it.
10. Generated examples and skills stay static. They must not write to `~/.config/quickshell`, start long-lived live widgets, or alter desktop state.

## Useful official example lessons

- `activate_linux/shell.qml`: `ShellRoot` + `Variants` creates one `PanelWindow` per monitor; `implicitWidth: content.width` and `implicitHeight: content.height` keep the shell surface sized to content.
- `volume-osd/shell.qml`: `LazyLoader` creates transient windows only while needed; `exclusiveZone: 0` and empty `Region {}` make passive OSDs non-reserving and click-through.
- `reload-popup/ReloadPopup.qml`: `MouseArea.hoverEnabled` lets an auto-hide progress animation pause while hovered.
- `wlogout/WLogout.qml`: fullscreen `PanelWindow` can use keyboard focus and `GridLayout`, but destructive commands belong behind stronger contracts than this sandbox currently has.
- `mixer/MixerEntry.qml`: service-backed widgets bind to Quickshell service objects and use `Layout.fillWidth` / controls for resizable rows; this is a later milestone after static component contracts.

## Out-of-scope for the current sandbox

- Hyprland-only IPC examples (`hyprctl`, Hyprland sockets, Hyprland focus grabs) are intentionally excluded from KDE/Wayland examples.
- Full lockscreen/logout/power controls are considered destructive or session-affecting. They are research references only until process-action contracts are hardened.
- Live promotion into `~/.config/quickshell` remains out-of-scope until the roadmap reaches promotion/rollback gates.
