from __future__ import annotations

from pathlib import Path

from .contracts import WidgetSpec


class ValidationError(RuntimeError):
    """Raised when a generated sandbox artifact violates the widget contract."""


def ensure_safe_output_root(out_dir: Path) -> Path:
    out_dir = out_dir.expanduser()
    if out_dir.exists() and out_dir.is_symlink():
        raise ValidationError(f"output root is a symlink: {out_dir}")
    resolved = out_dir.resolve(strict=False)
    for parent in [resolved, *resolved.parents]:
        if parent.exists() and parent.is_symlink():
            raise ValidationError(f"output path contains symlink parent: {parent}")
    return resolved


def ensure_path_inside(path: Path, root: Path) -> None:
    try:
        path.resolve(strict=False).relative_to(root.resolve(strict=False))
    except ValueError as exc:
        raise ValidationError(f"path escapes sandbox root: {path}") from exc


def validate_quickshell_qml(qml: str, spec: WidgetSpec) -> list[str]:
    errors: list[str] = []
    if "PanelWindow" not in qml:
        errors.append("missing PanelWindow")
    if "FloatingWindow" in qml:
        errors.append("FloatingWindow is forbidden for shell widgets")
    if "hyprctl" in qml:
        errors.append("hyprctl is forbidden in the KDE/Wayland path")

    if spec.has_system_time:
        for token in ["Timer", "new Date()", "Qt.formatDateTime"]:
            if token not in qml:
                errors.append(f"system_time binding missing {token}")
        if 'text: "12:00"' in qml or "text: '12:00'" in qml:
            errors.append("system_time binding uses static 12:00 placeholder")

    for action in spec.actions:
        marker = f"action-hitbox:{action.id}"
        if marker not in qml:
            errors.append(f"missing explicit action hitbox marker for {action.id}")
        if "MouseArea" not in qml:
            errors.append("actions require MouseArea hitboxes")
        if "containsMouse" not in qml:
            errors.append("actions require hover feedback")
        if "pressed" not in qml:
            errors.append("actions require pressed feedback")

    if errors:
        raise ValidationError("; ".join(errors))
    return ["quickshell-static-validation: PASS"]
