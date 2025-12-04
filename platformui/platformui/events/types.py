"""Common event type definitions."""

from __future__ import annotations

from dataclasses import dataclass
from typing import Any, Protocol


class EventType(str):
    """String-based event type identifier."""


class EventListener(Protocol):
    def __call__(self, event: "Event") -> None:  # pragma: no cover - structural
        ...


@dataclass(slots=True)
class Event:
    """Represents a dispatched event."""

    type: EventType
    source: "Widget"
    payload: Any = None


from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover
    from ..widgets.base import Widget
