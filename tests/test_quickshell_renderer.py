from __future__ import annotations

import json
import tempfile
import unittest
from pathlib import Path

from widget_pipeline.contracts import WidgetSpec
from widget_pipeline.renderers import QuickshellRenderer
from widget_pipeline.validation import ValidationError, validate_quickshell_qml


SIMPLE_SPEC = {
    "id": "simple-clock",
    "title": "Ember Clock",
    "width": 340,
    "height": 118,
    "theme": {
        "background": "#15100c",
        "border": "#6f4931",
        "text": "#ead8b7",
        "accent": "#d58a3a",
        "muted": "#8f7861",
    },
    "data_bindings": [
        {"id": "clock", "kind": "system_time", "update_interval_ms": 1000}
    ],
    "actions": [
        {"id": "menu", "label": "Menu", "decorative": True},
        {"id": "rest", "label": "Rest", "decorative": True},
    ],
}


class QuickshellRendererTests(unittest.TestCase):
    def test_generate_simple_clock_qml_static_contract(self) -> None:
        spec = WidgetSpec.from_dict(SIMPLE_SPEC)
        qml = QuickshellRenderer().render_qml(spec)

        self.assertIn("PanelWindow", qml)
        self.assertNotIn("FloatingWindow", qml)
        self.assertNotIn("hyprctl", qml)
        self.assertIn("Timer", qml)
        self.assertIn("new Date()", qml)
        self.assertIn("Qt.formatDateTime", qml)
        self.assertIn("action-hitbox:menu", qml)
        self.assertIn("action-hitbox:rest", qml)
        self.assertIn("containsMouse", qml)
        self.assertIn("pressed", qml)
        self.assertEqual(validate_quickshell_qml(qml, spec), ["quickshell-static-validation: PASS"])

    def test_render_writes_manifest_with_same_artifact_hash(self) -> None:
        spec = WidgetSpec.from_dict(SIMPLE_SPEC)
        with tempfile.TemporaryDirectory() as tmp:
            result = QuickshellRenderer().render(spec, Path(tmp) / "run")
            manifest = json.loads(result.manifest_path.read_text(encoding="utf-8"))
            qml = result.qml_path.read_text(encoding="utf-8")

        self.assertEqual(manifest["generated_artifacts"]["qml_path"], str(result.qml_path))
        self.assertEqual(manifest["generated_artifacts"]["qml_sha256"], result.qml_sha256)
        self.assertFalse(manifest["policy"]["live_config_write"])
        self.assertIn("PanelWindow", qml)
        self.assertIn("function-validation: SKIP action commands are decorative by contract", manifest["stages"])
        self.assertIn("artifact-function-validation: PASS", manifest["stages"])
        self.assertIn("desktop-promotion: SKIP no live promotion milestone", manifest["stages"])

    def test_validation_rejects_static_clock_placeholder(self) -> None:
        spec = WidgetSpec.from_dict(SIMPLE_SPEC)
        bad_qml = "PanelWindow { Text { text: \"12:00\" } }"
        with self.assertRaises(ValidationError):
            validate_quickshell_qml(bad_qml, spec)

    def test_non_decorative_action_requires_command(self) -> None:
        bad = dict(SIMPLE_SPEC)
        bad["actions"] = [{"id": "launch", "label": "Launch", "decorative": False}]
        with self.assertRaises(ValueError):
            WidgetSpec.from_dict(bad)


if __name__ == "__main__":
    unittest.main()
