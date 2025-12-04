"""Linux backend stub so GTK folks can kick the tires early."""

from __future__ import annotations

from ..base import Backend


class LinuxBackend(Backend):
    name = "linux"

    def run_event_loop(self) -> None:  # pragma: no cover - platform stub
        print("Linux event loop started")

    def stop_event_loop(self) -> None:  # pragma: no cover - platform stub
        print("Linux event loop stopped")

    def create_window(self, window):  # pragma: no cover - platform stub
        return {"handle": "gtk-window", "title": window.title}

    def show_window(self, window) -> None:  # pragma: no cover - platform stub
        print(f"Showing Linux window: {window.title}")
