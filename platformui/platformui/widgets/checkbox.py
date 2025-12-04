"""Checkbox widget."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional

from .base import Widget


@dataclass
class Checkbox(Widget):
    label: str = ""
    checked: bool = False
    on_change: Optional[Callable[["Checkbox", bool], None]] = None

    def toggle(self) -> None:
        self.set_checked(not self.checked)

    def set_checked(self, value: bool) -> None:
        if self.checked == value:
            return
        self.checked = value
        if self.on_change:
            self.on_change(self, value)
        self.dispatch_event("change", value)
