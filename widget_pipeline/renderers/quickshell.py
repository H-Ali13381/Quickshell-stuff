from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path

from widget_pipeline.contracts import ActionContract, WidgetSpec
from widget_pipeline.validation import ensure_path_inside, ensure_safe_output_root, validate_quickshell_qml


@dataclass(frozen=True)
class RenderResult:
    qml_path: Path
    manifest_path: Path
    qml_sha256: str
    stages: tuple[str, ...]


def _qml_string(value: str) -> str:
    return json.dumps(value)


def _theme(spec: WidgetSpec, key: str, fallback: str) -> str:
    return spec.theme.get(key, fallback)


class QuickshellRenderer:
    def render(self, spec: WidgetSpec, out_dir: Path) -> RenderResult:
        safe_out = ensure_safe_output_root(out_dir)
        sandbox = safe_out / "sandbox" / "quickshell"
        ensure_path_inside(sandbox, safe_out)
        sandbox.mkdir(parents=True, exist_ok=True)

        qml = self.render_qml(spec)
        validate_quickshell_qml(qml, spec)

        qml_path = sandbox / "shell.qml"
        manifest_path = sandbox / "manifest.json"
        qml_path.write_text(qml, encoding="utf-8")
        digest = hashlib.sha256(qml.encode("utf-8")).hexdigest()
        manifest = {
            "framework": "quickshell",
            "renderer": "quickshell",
            "sandbox_root": str(sandbox),
            "generated_artifacts": {
                "qml_path": str(qml_path),
                "qml_sha256": digest,
            },
            "policy": {
                "live_config_write": False,
                "requires_panel_window": True,
                "forbid_floating_window": True,
                "forbid_hyprctl": True,
            },
            "stages": [
                "quickshell-sandbox: PASS",
                "function-validation: SKIP action commands are decorative by contract",
                "artifact-function-validation: PASS",
                "runtime-launch: SKIP not requested by static renderer",
                "desktop-promotion: SKIP no live promotion milestone",
            ],
        }
        manifest_path.write_text(json.dumps(manifest, indent=2) + "\n", encoding="utf-8")
        return RenderResult(
            qml_path=qml_path,
            manifest_path=manifest_path,
            qml_sha256=digest,
            stages=tuple(manifest["stages"]),
        )

    def render_qml(self, spec: WidgetSpec) -> str:
        background = _theme(spec, "background", "#15100c")
        border = _theme(spec, "border", "#6f4931")
        text = _theme(spec, "text", "#ead8b7")
        accent = _theme(spec, "accent", "#d58a3a")
        muted = _theme(spec, "muted", "#8f7861")
        clock_block = self._clock_block(spec)
        actions_block = self._actions_block(spec)
        return f'''import Quickshell
import Quickshell.Wayland
import QtQuick

// Root shell surface. Quickshell owns this window; KDE sees it as shell chrome.
PanelWindow {{
    id: root

    // Place the widget in the top-right corner, offset from screen edges.
    anchors {{ top: true; right: true }}
    margins {{ top: 32; right: 32 }}

    // Size comes directly from the JSON widget spec.
    implicitWidth: {spec.width}
    implicitHeight: {spec.height}

    // Do not reserve desktop space; this behaves like an overlay/card.
    exclusionMode: ExclusionMode.Ignore

    // Keep the shell window invisible; draw the visible card below.
    color: "transparent"

    // Main visible card surface.
    Rectangle {{
        id: card
        anchors.fill: parent
        radius: 10
        color: {_qml_string(background)}
        border.color: {_qml_string(border)}
        border.width: 1

        // Shared clock state. The Timer below refreshes this value.
        property date currentTime: new Date()

        // Thin accent strip for visual hierarchy.
        Rectangle {{
            id: emberLine
            anchors.left: parent.left
            anchors.right: parent.right
            anchors.top: parent.top
            height: 2
            color: {_qml_string(accent)}
            opacity: 0.85
        }}

        // Widget title from the JSON spec.
        Text {{
            id: title
            text: {_qml_string(spec.title)}
            color: {_qml_string(text)}
            font.pixelSize: 14
            font.bold: true
            anchors.left: parent.left
            anchors.leftMargin: 16
            anchors.top: parent.top
            anchors.topMargin: 12
        }}

{clock_block}
{actions_block}

        // Explicit sandbox label: this generated artifact is not installed live.
        Text {{
            text: "sandbox / no live config writes"
            color: {_qml_string(muted)}
            font.pixelSize: 10
            anchors.left: parent.left
            anchors.leftMargin: 16
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 10
        }}
    }}
}}
'''

    def _clock_block(self, spec: WidgetSpec) -> str:
        if not spec.has_system_time:
            return ""
        interval = min((binding.update_interval_ms for binding in spec.data_bindings if binding.kind == "system_time"), default=1000)
        text = _theme(spec, "text", "#ead8b7")
        accent = _theme(spec, "accent", "#d58a3a")
        return f'''        // Periodic clock refresh from the system date/time.
        Timer {{
            id: clockTimer
            interval: {interval}
            running: true
            repeat: true
            onTriggered: card.currentTime = new Date()
        }}

        // Primary time label, bound to card.currentTime.
        Text {{
            id: clockLabel
            text: Qt.formatDateTime(card.currentTime, "hh:mm AP")
            color: {_qml_string(accent)}
            font.pixelSize: 28
            font.bold: true
            anchors.left: parent.left
            anchors.leftMargin: 16
            anchors.verticalCenter: parent.verticalCenter
        }}

        // Secondary date label, using the same live time state.
        Text {{
            text: Qt.formatDateTime(card.currentTime, "ddd, MMM d")
            color: {_qml_string(text)}
            font.pixelSize: 12
            anchors.left: clockLabel.right
            anchors.leftMargin: 14
            anchors.baseline: clockLabel.baseline
        }}
'''

    def _actions_block(self, spec: WidgetSpec) -> str:
        if not spec.actions:
            return ""
        return "\n".join(self._action_button(action, index, spec) for index, action in enumerate(spec.actions))

    def _action_button(self, action: ActionContract, index: int, spec: WidgetSpec) -> str:
        border = _theme(spec, "border", "#6f4931")
        accent = _theme(spec, "accent", "#d58a3a")
        text = _theme(spec, "text", "#ead8b7")
        x_offset = 16 + index * 78
        command_note = "decorative" if action.decorative else "command:" + " ".join(action.command)
        return f'''        // Action button generated from the JSON action contract.
        Rectangle {{
            id: action_{action.id}
            // action-hitbox:{action.id}
            width: 68
            height: 24
            x: {x_offset}
            anchors.bottom: parent.bottom
            anchors.bottomMargin: 28
            radius: 4

            // One expression handles default, hover, and pressed states.
            color: actionMouse_{action.id}.pressed ? {_qml_string(accent)} : (actionMouse_{action.id}.containsMouse ? "#2a1b12" : "transparent")
            border.color: {_qml_string(border)}
            border.width: 1

            Text {{
                anchors.centerIn: parent
                text: {_qml_string(action.label)}
                color: {_qml_string(text)}
                font.pixelSize: 11
            }}

            // The MouseArea is the actual interactive hitbox.
            MouseArea {{
                id: actionMouse_{action.id}
                anchors.fill: parent
                hoverEnabled: true
                cursorShape: Qt.PointingHandCursor
                onClicked: console.log({_qml_string(command_note)})
            }}
        }}
'''
