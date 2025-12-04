# PlatformUI

PlatformUI is a Python-native UI toolkit that lets you build real desktop apps without cramming a browser into every window. It talks directly to the system toolkits (WinUI, AppKit, GTK) so your app looks like it belongs on the machine your users actually own.

## Why PlatformUI?
1. **Feels native** – Widgets are mapped to the OS controls, so you get proper fonts, animations, and accessibility for free.
2. **Friendly to Python devs** – Small, expressive API surface; no JS/HTML detours.
3. **Fast to ship** – Ship a single codebase to Windows, macOS, and Linux while keeping the bundle lean.

## Key Features
- Application lifecycle manager with backend auto-detection.
- Window abstraction plus `VBox`, `HBox`, and `Grid` layouts.
- Core widget set: Label, Button, TextField, Checkbox, Dropdown, Slider, ListView, TreeView, and Container.
- Unified event dispatcher and type-safe event metadata.
- Theming helper that adapts to each platform’s accent colors.
- Stubbed Win/macOS/Linux backends so you can prototype the API before wiring in full bindings.

## Getting Started

```bash
git clone https://example.com/platformui.git
cd PlatformUI
pip install -e .
```

### Say Hello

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

## Project Structure

```
platformui/
├── platformui/           # Package source
├── docs/                 # Getting Started, API reference
├── examples/             # Sample apps (coming soon)
├── tests/                # Unit + integration suites
├── CHANGELOG.md          # Release notes
└── pyproject.toml        # Build metadata
```

## Roadmap Snapshot
- ✅ Phase 1: Foundation (scaffolding, app/window/core backends)
- 🚧 Phase 2: Core widgets & Win backend hardening
- 🗺️ Phase 3+: macOS/Linux production bindings, advanced widgets, theming, docs polish

Check `plan.md` for the full, living roadmap (it stays out of Git thanks to `.gitignore`).

## Contributing
1. Fork & clone
2. Create a virtual env (`python -m venv .venv`)
3. Install dev deps (`pip install -e .`)
4. Run tests (`pytest` – suites landing soon)

Open an issue if you’re unsure where to start—we love pairing on platform bindings and widgets.

## License

MIT. Use it, remix it, ship something delightful.
