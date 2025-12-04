"""Playful Windows backend stub so you can see how the API hangs together."""

from __future__ import annotations

from ..base import Backend


class WindowsBackend(Backend):
    name = "windows"

    def run_event_loop(self) -> None:  # pragma: no cover - platform stub
        print("Windows event loop started")

    def stop_event_loop(self) -> None:  # pragma: no cover - platform stub
        print("Windows event loop stopped")

    def create_window(self, window):  # pragma: no cover - platform stub
        return {"handle": "win-window", "title": window.title}

    def show_window(self, window) -> None:  # pragma: no cover - platform stub
        print(f"Showing Windows window: {window.title}")
