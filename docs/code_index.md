# PlatformUI Code Index

A friendly tour of the source tree so you always know where to drop anchor.

## Root Level
- `pyproject.toml` – Build metadata and dependency definitions.
- `CHANGELOG.md` – Release history with human-readable highlights.
- `README.md` – High-level pitch, onboarding steps, and roadmap snapshot.
- `docs/` – Reference guides (`getting_started`, `api_reference`, and this index).
- `examples/` – Placeholder for upcoming sample apps.
- `tests/` – Test suites live here as they arrive.

## `platformui/` Package
- `__init__.py` – Re-exports the public API so `import platformui as ui` feels clean.
- `app.py` – Ties your Python process to the selected backend event loop.
- `window.py` – Creates top-level windows and hands them the layout tree.

### Backends
- `backends/base.py` – Abstract interface every backend promises to implement.
- `backends/windows|macos|linux/` – Platform stubs for WinUI, AppKit, and GTK.
- `backends/__init__.py` – Registry plus auto-detection logic.

### Widgets & Layouts
- `widgets/base.py` – Core `Widget` and `ContainerWidget` behaviors, including event helpers.
- `widgets/*.py` – Individual widget implementations (Button, TextField, ListView, etc.).
- `layouts/base.py` – Shared layout plumbing such as padding/spacing.
- `layouts/vertical|horizontal|grid.py` – Concrete layout containers.

### Events & Styling
- `events/types.py` – Event dataclass and type aliases.
- `events/dispatcher.py` – Minimal signal/slot-style dispatcher.
- `styling/theme.py` – Default per-platform theme definitions.

### Utilities
- `utils/platform.py` – Platform detection helpers.
- `utils/threading.py` – Guardrails to ensure UI work stays on the correct thread.
- `utils/__init__.py` – Re-exports shared helpers.

Use this file as a breadcrumb trail anytime you’re spelunking through the codebase.
