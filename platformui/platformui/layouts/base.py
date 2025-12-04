"""Layout helpers that keep widgets spaced, padded, and happy."""

from __future__ import annotations

from ..widgets.base import ContainerWidget, Widget


class Layout(ContainerWidget):
    """Base class for layout containers."""

    def __init__(self, *children: Widget, spacing: int = 0, padding: int = 0):
        super().__init__(*children)
        self.spacing = spacing
        self.padding = padding

    def add(self, *children: Widget) -> None:
        super().add(*children)
        self.arrange()

    def arrange(self) -> None:
        """Request backend to rearrange children."""
        if self._window and self._window._backend:
            self._window._backend.notify_widget_updated(self)
