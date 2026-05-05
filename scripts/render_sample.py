#!/usr/bin/env python3
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

PROJECT_ROOT = Path(__file__).resolve().parents[1]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from widget_pipeline.contracts import WidgetSpec
from widget_pipeline.renderers import QuickshellRenderer


def main() -> int:
    parser = argparse.ArgumentParser(description="Render a widget spec into a Quickshell sandbox artifact.")
    parser.add_argument("--spec", required=True, help="Path to widget spec JSON")
    parser.add_argument("--out", required=True, help="Output directory for sandbox artifacts")
    args = parser.parse_args()

    spec_data = json.loads(Path(args.spec).read_text(encoding="utf-8"))
    spec = WidgetSpec.from_dict(spec_data)
    result = QuickshellRenderer().render(spec, Path(args.out))
    print(f"qml_path={result.qml_path}")
    print(f"manifest_path={result.manifest_path}")
    print(f"qml_sha256={result.qml_sha256}")
    for stage in result.stages:
        print(stage)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
