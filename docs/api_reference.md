# PlatformUI API Reference

This document summarizes the most important classes exported by `platformui`.

## Application
- `Application(name: str, backend_name: Optional[str] = None)`
- `.run()` starts the backend event loop.
- `.quit()` stops it.
- `.create_window(**kwargs)` convenience helper.

## Window
- `Window(title="PlatformUI Window", width=800, height=600, content=None)`
- `.show()` attaches content and displays on the backend.

## Layouts
- `VBox`, `HBox`, `Grid` all derive from `Layout`.
- Layouts accept child widgets via constructor or `.add()`.

## Widgets
- Common widgets share the `Widget` base class.
- Event hooks are consistently named (`on_click`, `on_change`, etc.) and dispatch platform events via `dispatch_event`.

Refer to `widgets.md` for detailed widget-specific options.
