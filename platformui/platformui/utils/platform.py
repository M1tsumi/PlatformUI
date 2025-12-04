"""Platform detection utilities."""

from __future__ import annotations

import sys


def get_platform() -> str:
    """Return the normalized platform name."""

    platform = sys.platform
    if platform.startswith("win"):
        return "windows"
    if platform == "darwin":
        return "macos"
    return "linux"
