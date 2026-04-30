# smartmonitor-hid

Experimental standalone library prototype for 3.5" SmartMonitor HID displays.

This folder is intentionally isolated from the main project. It is a first pass
at extracting the SmartMonitor-specific logic into a separate optional Python
package instead of keeping it tightly coupled to the main bitmap-driven monitor
application.

## Purpose

The SmartMonitor HID device family uses a different display model:

- upload a proprietary `img.dat` theme first
- then send raw metric values and time packets
- the display renders those values internally

Because of that, it does not fit well into a normal framebuffer-style backend.
This package is a prototype for a cleaner separation.

## Scope of This Prototype

Included:

- hidraw transport with SmartMonitor HID auto-detection
- reset / YMODEM entry / theme upload
- runtime tag packet sender
- datetime sender
- runtime metric/tag mapping helpers
- a small high-level client wrapper
- `.ui` abstraction layer
- `.img.dat` parser abstraction
- compiler facade for `.ui -> img.dat`

Not included yet:

- `.ui` / `.dat` compiler
- UI editor
- sensor collectors from the main application
- integration with the existing `config.yaml` / theme metadata layout

## Package Layout

- `src/smartmonitor_hid/protocol.py`
  - protocol constants and small runtime dataclasses
- `src/smartmonitor_hid/transport.py`
  - low-level hidraw transport + YMODEM upload flow
- `src/smartmonitor_hid/runtime.py`
  - theme sensor mapping helpers
- `src/smartmonitor_hid/client.py`
  - small high-level API for upload/runtime operations
- `src/smartmonitor_hid/theme.py`
  - standalone theme / record dataclasses
- `src/smartmonitor_hid/ui.py`
  - `.ui` encode/decode + bundle abstraction
- `src/smartmonitor_hid/imgdat.py`
  - compiled `img.dat` parser abstraction
- `src/smartmonitor_hid/compiler.py`
  - compiler facade

## Example

```python
from pathlib import Path

from smartmonitor_hid import (
    SmartMonitorClient,
    ThemeCompiler,
    ThemeSensorSpec,
    ThemeWidgetSpec,
)

client = SmartMonitorClient.auto()

client.upload_theme(Path("img.dat"))
client.send_datetime()

widgets = [
    ThemeWidgetSpec(
        object_name="cpu_temp",
        widget_type=1,
        sensor=ThemeSensorSpec(
            fast_sensor=1,
            sensor_type_name="Temperature",
            sensor_name="CPU Package",
            reading_name="CPU Temperature",
        ),
    ),
]

mapping = client.build_theme_tag_mapping(widgets)
client.send_runtime_metrics(mapping, {"CPU_TEMP": 42})

compiler = ThemeCompiler()
compiled = compiler.compile_ui_file("theme.ui")
Path("img.dat").write_bytes(compiled)
```

## Relationship to the Main Project

This is only a prototype extraction folder. It does not change the main
project. The goal is to show that the HID SmartMonitor support can realistically
be split into a separate library with its own protocol/theme/runtime model.

At the moment, the `.ui` / `.img.dat` abstraction and compiler facade still
bridge into the reverse-engineered modules from the surrounding repository
instead of reimplementing the full parser/compiler stack internally.

## License

This prototype is derived from GPL-licensed code in the surrounding project and
should be treated as GPL-compatible extraction work.
