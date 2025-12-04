"""Base widget behaviors with a friendly, platform-aware vibe."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Callable, Dict, List, Optional


EventHandler = Callable[["Widget", Any], None]


@dataclass
class Widget:
    """Abstract base class that every PlatformUI widget builds upon."""

    id: Optional[str] = None
    enabled: bool = True
    visible: bool = True

    _window: Optional["Window"] = field(init=False, default=None, repr=False)
    _parent: Optional["Widget"] = field(init=False, default=None, repr=False)
    _event_handlers: Dict[str, List[EventHandler]] = field(init=False, default_factory=dict, repr=False)

    def attach(self, window: "Window") -> None:
        self._window = window
        for child in self.children:
            child.attach(window)

    @property
    def children(self) -> List["Widget"]:
        return []

    def add_event_handler(self, event: str, handler: EventHandler) -> None:
        self._event_handlers.setdefault(event, []).append(handler)

    def dispatch_event(self, event: str, payload: Any = None) -> None:
        for handler in self._event_handlers.get(event, []):
            handler(self, payload)


class ContainerWidget(Widget):
    """Mixin for widgets that enjoy carrying other widgets around."""

    def __init__(self, *children: Widget, id: Optional[str] = None):
        super().__init__(id=id)
        self._children: List[Widget] = list(children)
        for child in self._children:
            child._parent = self

    @property
    def children(self) -> List[Widget]:
        return self._children

    def add(self, *children: Widget) -> None:
        for child in children:
            child._parent = self
            self._children.append(child)


from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover
    from ..window import Window
