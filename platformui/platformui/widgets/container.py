"""Generic container widget implementations."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Iterable

from .base import ContainerWidget, Widget


@dataclass
class Container(ContainerWidget):
    """Simple container that groups multiple widgets without specific layout."""

    def __init__(self, *children: Widget):
        super().__init__(*children)

    def extend(self, widgets: Iterable[Widget]) -> None:
        for widget in widgets:
            self.add(widget)
