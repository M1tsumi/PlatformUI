"""Horizontal layout container that lines widgets up shoulder to shoulder."""

from __future__ import annotations

from .base import Layout


class HBox(Layout):
    """Simple horizontal stack layout."""

    def __init__(self, *children, spacing: int = 0, padding: int = 0):
        super().__init__(*children, spacing=spacing, padding=padding)

    def arrange(self) -> None:  # pragma: no cover - layout stub
        super().arrange()
