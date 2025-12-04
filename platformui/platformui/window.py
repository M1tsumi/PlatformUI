"""Window helpers that wrap the native chrome without the fuss."""

from __future__ import annotations

from dataclasses import dataclass, field
from typing import Optional

from .backends import get_backend


@dataclass
class Window:
    """Represents the top-level window your users will actually see."""

    title: str = "PlatformUI Window"
    width: int = 800
    height: int = 600
    app: Optional["Application"] = None
    backend_name: Optional[str] = None
    content: Optional["Widget"] = None

    _backend = field(init=False, repr=False)
    _native_handle = field(init=False, default=None, repr=False)

    def __post_init__(self) -> None:
        backend_provider = self.app._backend if self.app else get_backend(self.backend_name)
        self._backend = backend_provider
        self._native_handle = self._backend.create_window(self)

    def show(self) -> None:
        if self.content:
            self.content.attach(self)
        self._backend.show_window(self)


from typing import TYPE_CHECKING

if TYPE_CHECKING:  # pragma: no cover - circulars
    from .app import Application
    from .widgets.base import Widget
