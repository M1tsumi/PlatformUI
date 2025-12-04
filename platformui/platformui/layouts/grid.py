"""Grid layout container."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

from .base import Layout
from ..widgets.base import Widget


@dataclass
class Grid(Layout):
    """Simple grid layout with row/column positioning."""

    _positions: Dict[Widget, Tuple[int, int]] = None

    def __post_init__(self) -> None:
        if self._positions is None:
            self._positions = {}
        super().__post_init__()

    def add_at(self, widget: Widget, row: int, column: int) -> None:
        self.add(widget)
        self._positions[widget] = (row, column)
        self.arrange()
