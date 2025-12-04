"""macOS backend stub with enough personality to demo the flow."""

from __future__ import annotations

from ..base import Backend


class MacOSBackend(Backend):
    name = "macos"

    def run_event_loop(self) -> None:  # pragma: no cover - platform stub
        print("macOS event loop started")

    def stop_event_loop(self) -> None:  # pragma: no cover - platform stub
        print("macOS event loop stopped")

    def create_window(self, window):  # pragma: no cover - platform stub
        return {"handle": "mac-window", "title": window.title}

    def show_window(self, window) -> None:  # pragma: no cover - platform stub
        print(f"Showing macOS window: {window.title}")
