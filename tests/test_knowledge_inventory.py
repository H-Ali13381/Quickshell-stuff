from __future__ import annotations

import subprocess
import sys
import unittest
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


class KnowledgeInventoryTest(unittest.TestCase):
    def test_project_local_skill_and_example_inventory(self) -> None:
        result = subprocess.run(
            [sys.executable, "scripts/validate_knowledge_inventory.py"],
            cwd=ROOT,
            text=True,
            capture_output=True,
            check=False,
        )
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertIn("validated", result.stdout)

    def test_skill_index_mentions_how_to_load_local_skills(self) -> None:
        index = (ROOT / "docs" / "skill-index.md").read_text(encoding="utf-8")
        self.assertIn("Load them by reading", index)
        self.assertIn("skills/quickshell-panel-window/SKILL.md", index)
        self.assertIn("examples/quickshell/standalone/panel-corner-card.qml", index)

    def test_research_sources_are_not_empty_notes(self) -> None:
        sources = (ROOT / "docs" / "research-sources.md").read_text(encoding="utf-8")
        self.assertIn("Research date: 2026-05-05", sources)
        self.assertIn("c6d1236efe265ae34e8c78a27ee9e196ea19d895", sources)
        self.assertIn("Actionable rules for this repo", sources)


if __name__ == "__main__":
    unittest.main()
