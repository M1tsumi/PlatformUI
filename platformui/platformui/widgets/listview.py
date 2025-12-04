"""ListView widget."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List, Optional

from .base import Widget


@dataclass
class ListView(Widget):
    items: List[str] = field(default_factory=list)
    selected_indices: List[int] = field(default_factory=list)
    on_select: Optional[Callable[["ListView", List[int]], None]] = None

    def select(self, indices: List[int]) -> None:
        normalized = [i for i in indices if 0 <= i < len(self.items)]
        self.selected_indices = normalized
        if self.on_select:
            self.on_select(self, normalized)
        self.dispatch_event("select", normalized)
