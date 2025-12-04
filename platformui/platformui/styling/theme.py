"""Platform-aware theming helpers."""

from __future__ import annotations

from dataclasses import dataclass

from ..utils.platform import get_platform


@dataclass(frozen=True)
class Theme:
    name: str
    accent_color: str
    background_color: str
    text_color: str


_DEFAULT_THEMES = {
    "windows": Theme("Windows", "#0078D7", "#F3F3F3", "#1B1B1B"),
    "macos": Theme("macOS", "#0A84FF", "#FFFFFF", "#000000"),
    "linux": Theme("Linux", "#2D8C3C", "#F5F5F5", "#111111"),
}


def get_default_theme() -> Theme:
    platform = get_platform()
    return _DEFAULT_THEMES.get(platform, _DEFAULT_THEMES["linux"])
