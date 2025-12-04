"""Threading helpers for PlatformUI."""

from __future__ import annotations

import threading


_UI_THREAD = None


def ensure_ui_thread() -> None:
    """Ensure UI operations happen on the main thread."""

    global _UI_THREAD
    current = threading.current_thread()
    if _UI_THREAD is None:
        _UI_THREAD = current
    elif _UI_THREAD is not current:
        raise RuntimeError("UI operations must run on the thread that initialized PlatformUI")
