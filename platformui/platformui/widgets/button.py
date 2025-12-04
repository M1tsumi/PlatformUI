"""Button widget."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, Optional

from .base import Widget


@dataclass
class Button(Widget):
    label: str = "Button"
    on_click: Optional[Callable[["Button"], None]] = field(default=None, repr=False)

    def click(self) -> None:
        if self.on_click:
            self.on_click(self)
        self.dispatch_event("click")
