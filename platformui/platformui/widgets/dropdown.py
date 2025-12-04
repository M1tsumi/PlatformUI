"""Dropdown widget."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List, Optional

from .base import Widget


@dataclass
class Dropdown(Widget):
    options: List[str] = field(default_factory=list)
    selected_index: int = -1
    on_change: Optional[Callable[["Dropdown", str], None]] = None

    def select(self, index: int) -> None:
        if 0 <= index < len(self.options):
            self.selected_index = index
            value = self.options[index]
            if self.on_change:
                self.on_change(self, value)
            self.dispatch_event("change", value)
