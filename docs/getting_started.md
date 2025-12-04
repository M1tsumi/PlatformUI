# Getting Started with PlatformUI

PlatformUI lets you build native-looking desktop applications using pure Python. This quickstart walks you through installing the package and rendering your first window.

## Installation

```bash
pip install -e .
```

## Hello World

```python
import platformui as ui

app = ui.Application("Hello")
window = ui.Window(title="Hello PlatformUI", width=400, height=300)
label = ui.Label("Welcome to PlatformUI!")
window.content = label
window.show()
app.run()
```

Because PlatformUI uses native widgets, the window above will use the correct system controls for your OS.
