# PlatformUI

![License](https://img.shields.io/badge/license-Apache%202.0-blue.svg)
![Python](https://img.shields.io/badge/python-3.9%2B-brightgreen.svg)
![Platform](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-lightgrey.svg)
![Status](https://img.shields.io/badge/status-early%20development-orange.svg)

Native desktop GUIs in Python without the Electron tax.

PlatformUI talks directly to the OS—WinUI on Windows, AppKit on macOS, GTK on Linux. Your app gets real native widgets, not some web view pretending to be a desktop app.

## The problem

You've got a Python script that needs a GUI. Maybe it's an internal tool, maybe a side project. You look at your options and they all involve bundling Chromium. Suddenly your 50KB utility is a 200MB download.

That seems... excessive.

## What this does differently

PlatformUI uses the UI toolkit that's already on the user's machine:

- Native widgets that match the OS. Screen readers work. Keyboard navigation works. Dark mode works. All the accessibility stuff the platform provides, you get for free.
- Pure Python. No HTML templates, no CSS files, no JavaScript callbacks. Just Python.
- Same code runs on Windows, macOS, and Linux. Write it once, ship it everywhere.

## Current features

- Application and window management
- Layout containers: `VBox`, `HBox`, `Grid`
- Widgets: Label, Button, TextField, Checkbox, Dropdown, Slider, ListView, TreeView
- Event handling that actually makes sense
- Platform-appropriate styling
- Stub backends for API exploration

## Installation

```bash
git clone https://github.com/yourname/platformui.git
cd platformui
pip install -e .
```

## Quick example

```python
import platformui as ui

def main():
    app = ui.Application("Hello PlatformUI")
    window = ui.Window(title="Hello", width=400, height=280)

    layout = ui.VBox(spacing=12, padding=16)
    greeting = ui.Label("Enter your name:")
    field = ui.TextField(placeholder="Ada Lovelace")
    result = ui.Label("")

    def on_click(_):
        result.text = f"Hello, {field.text or 'friend'}!"

    button = ui.Button("Greet", on_click=on_click)
    layout.add(greeting, field, button, result)

    window.content = layout
    window.show()
    app.run()

if __name__ == "__main__":
    main()
```

## Repository structure

```
platformui/
├── platformui/           # Main package
├── docs/                 # Documentation
├── examples/             # Sample applications
├── tests/                # Test suite
├── CHANGELOG.md
└── pyproject.toml
```

## Status

Phase 1 is complete—basic app lifecycle, window management, and the backend abstraction layer. Currently working on Phase 2: fleshing out the widget set and getting the Windows backend production-ready. After that comes macOS and Linux backends, more widgets, and documentation.

See `plan.md` for the full roadmap.

## Contributing

Fork the repo, create a virtualenv, install with `pip install -e .`, and run tests with `pytest`. If you're not sure where to start, open an issue and we can figure out something that matches your interests.

## License

Apache 2.0
