"""TextField widget."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Optional

from .base import Widget


@dataclass
class TextField(Widget):
    text: str = ""
    placeholder: str = ""
    on_change: Optional[Callable[["TextField", str], None]] = None

    def set_text(self, value: str) -> None:
        self.text = value
        if self.on_change:
            self.on_change(self, value)
        self.dispatch_event("change", value)
