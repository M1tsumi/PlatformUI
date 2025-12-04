"""Application lifecycle management with native-event-loop friendliness."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .backends import get_backend


@dataclass
class Application:
    """Wraps your app name and points it at the right backend event loop."""

    name: str
    backend_name: Optional[str] = None
    _running: bool = field(init=False, default=False)

    def __post_init__(self) -> None:
        self._backend = get_backend(self.backend_name)

    def run(self) -> None:
        """Start the application event loop."""
        if self._running:
            return
        self._running = True
        self._backend.run_event_loop()

    def quit(self) -> None:
        """Request application shutdown."""
        if not self._running:
            return
        self._running = False
        self._backend.stop_event_loop()

    def create_window(self, **kwargs):
        from .window import Window

        return Window(app=self, **kwargs)
