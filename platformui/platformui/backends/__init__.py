"""Backstage crew that wires PlatformUI up to the right runtime backend."""

from __future__ import annotations

from typing import Dict, Type

from .base import Backend
from .windows.backend import WindowsBackend
from .macos.backend import MacOSBackend
from .linux.backend import LinuxBackend
from ..utils.platform import get_platform

_BACKEND_REGISTRY: Dict[str, Type[Backend]] = {
    "windows": WindowsBackend,
    "macos": MacOSBackend,
    "linux": LinuxBackend,
}


def register_backend(name: str, backend_cls: Type[Backend]) -> None:
    """Let the framework know about a new backend implementation."""

    _BACKEND_REGISTRY[name] = backend_cls


def get_backend(name: str | None = None) -> Backend:
    """Return a backend instance, auto-detecting the platform when not provided."""

    target = name or get_platform()
    backend_cls = _BACKEND_REGISTRY.get(target)
    if backend_cls is None:
        raise RuntimeError(f"Unsupported platform: {target}")
    return backend_cls()
