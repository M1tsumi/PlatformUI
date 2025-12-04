"""Slider widget."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional

from .base import Widget


@dataclass
class Slider(Widget):
    minimum: float = 0.0
    maximum: float = 1.0
    value: float = 0.0
    on_change: Optional[Callable[["Slider", float], None]] = None

    def set_value(self, value: float) -> None:
        clamped = max(self.minimum, min(self.maximum, value))
        if clamped == self.value:
            return
        self.value = clamped
        if self.on_change:
            self.on_change(self, clamped)
        self.dispatch_event("change", clamped)
