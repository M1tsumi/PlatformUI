"""Label widget."""

from __future__ import annotations

from dataclasses import dataclass

from .base import Widget


@dataclass
class Label(Widget):
    text: str = ""
