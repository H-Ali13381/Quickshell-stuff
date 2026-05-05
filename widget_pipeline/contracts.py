from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any


def _required_str(data: dict[str, Any], key: str) -> str:
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{key} must be a non-empty string")
    return value.strip()


@dataclass(frozen=True)
class ActionContract:
    id: str
    label: str
    decorative: bool = True
    command: tuple[str, ...] = ()

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "ActionContract":
        command_value = data.get("command", [])
        if command_value is None:
            command: tuple[str, ...] = ()
        elif isinstance(command_value, list) and all(isinstance(item, str) for item in command_value):
            command = tuple(command_value)
        else:
            raise ValueError("action.command must be a list of strings when present")
        decorative = bool(data.get("decorative", not command))
        if decorative is False and not command:
            raise ValueError("non-decorative actions must declare a command")
        return cls(
            id=_required_str(data, "id"),
            label=_required_str(data, "label"),
            decorative=decorative,
            command=command,
        )


@dataclass(frozen=True)
class DataBinding:
    id: str
    kind: str
    update_interval_ms: int = 1000

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "DataBinding":
        interval = data.get("update_interval_ms", 1000)
        if not isinstance(interval, int) or interval < 100:
            raise ValueError("data binding update_interval_ms must be an integer >= 100")
        return cls(
            id=_required_str(data, "id"),
            kind=_required_str(data, "kind"),
            update_interval_ms=interval,
        )


@dataclass(frozen=True)
class WidgetSpec:
    id: str
    title: str
    role: str = "corner_card"
    width: int = 320
    height: int = 96
    theme: dict[str, str] = field(default_factory=dict)
    actions: tuple[ActionContract, ...] = ()
    data_bindings: tuple[DataBinding, ...] = ()

    @classmethod
    def from_dict(cls, data: dict[str, Any]) -> "WidgetSpec":
        width = data.get("width", 320)
        height = data.get("height", 96)
        if not isinstance(width, int) or width < 80:
            raise ValueError("width must be an integer >= 80")
        if not isinstance(height, int) or height < 40:
            raise ValueError("height must be an integer >= 40")

        theme = data.get("theme", {})
        if not isinstance(theme, dict) or not all(isinstance(k, str) and isinstance(v, str) for k, v in theme.items()):
            raise ValueError("theme must be an object of string keys and string values")

        actions_raw = data.get("actions", [])
        if not isinstance(actions_raw, list):
            raise ValueError("actions must be a list")

        bindings_raw = data.get("data_bindings", [])
        if not isinstance(bindings_raw, list):
            raise ValueError("data_bindings must be a list")

        return cls(
            id=_required_str(data, "id"),
            title=_required_str(data, "title"),
            role=str(data.get("role", "corner_card")),
            width=width,
            height=height,
            theme=dict(theme),
            actions=tuple(ActionContract.from_dict(item) for item in actions_raw),
            data_bindings=tuple(DataBinding.from_dict(item) for item in bindings_raw),
        )

    @property
    def has_system_time(self) -> bool:
        return any(binding.kind == "system_time" for binding in self.data_bindings)
