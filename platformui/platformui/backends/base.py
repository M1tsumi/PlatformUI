"""Contracts that every PlatformUI backend agrees to follow."""

from __future__ import annotations

from abc import ABC, abstractmethod
from typing import Protocol


class BackendWidget(Protocol):
    """Loose protocol describing the UI objects a backend knows how to poke."""

    def invalidate(self) -> None:  # pragma: no cover - structural stub
        ...


class Backend(ABC):
    """Common interface each platform implementation signs up for."""

    name: str = "base"

    @abstractmethod
    def run_event_loop(self) -> None:
        """Start the native event loop."""

    @abstractmethod
    def stop_event_loop(self) -> None:
        """Stop the native event loop."""

    @abstractmethod
    def create_window(self, window: "Window") -> object:
        """Create a native window and return its handle."""

    @abstractmethod
    def show_window(self, window: "Window") -> None:
        """Make the provided window visible."""

    def notify_widget_updated(self, widget: "Widget") -> None:
        """Hook for subclasses when widget state changes."""


# Local imports for type checking only
from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover - circular imports avoided at runtime
    from ..window import Window
    from ..widgets.base import Widget
