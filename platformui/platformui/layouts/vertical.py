"""Vertical stack layout that keeps controls marching downward."""

from __future__ import annotations

from .base import Layout


class VBox(Layout):
    """Simple vertical stack layout."""

    def __init__(self, *children, spacing: int = 0, padding: int = 0):
        super().__init__(*children, spacing=spacing, padding=padding)

    def arrange(self) -> None:  # pragma: no cover - layout stub
        super().arrange()
