"""Simple event dispatcher implementation."""

from __future__ import annotations

from collections import defaultdict
from typing import DefaultDict, List

from .types import Event, EventListener, EventType


class EventDispatcher:
    """Dispatches events to registered listeners."""

    def __init__(self) -> None:
        self._listeners: DefaultDict[EventType, List[EventListener]] = defaultdict(list)

    def subscribe(self, event_type: EventType, listener: EventListener) -> None:
        self._listeners[event_type].append(listener)

    def unsubscribe(self, event_type: EventType, listener: EventListener) -> None:
        listeners = self._listeners.get(event_type, [])
        if listener in listeners:
            listeners.remove(listener)

    def emit(self, event: Event) -> None:
        for listener in list(self._listeners.get(event.type, [])):
            listener(event)
