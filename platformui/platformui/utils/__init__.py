"""Utility helpers exposed by PlatformUI."""

from .platform import get_platform
from .threading import ensure_ui_thread

__all__ = ["get_platform", "ensure_ui_thread"]
