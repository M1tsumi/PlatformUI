"""TreeView widget."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Callable, List, Optional

from .base import Widget


@dataclass
class TreeNode:
    label: str
    children: List["TreeNode"] = field(default_factory=list)
    expanded: bool = True


@dataclass
class TreeView(Widget):
    nodes: List[TreeNode] = field(default_factory=list)
    on_select: Optional[Callable[["TreeView", TreeNode], None]] = None

    def select(self, node: TreeNode) -> None:
        if self.on_select:
            self.on_select(self, node)
        self.dispatch_event("select", node)
