# SmartMonitor HID Integration Note

This adapter demonstrates a way to use the original
`turing-smart-screen-python` project with the SmartMonitor HID device family
without modifying the upstream project directory in place.

## Approach

Instead of patching the upstream source tree directly, the adapter uses an
overlay runtime model:

1. start from a clean upstream project copy
2. build a temporary runtime tree
3. overlay SmartMonitor HID-specific files from the fork
4. launch the merged runtime tree

This keeps the original upstream project untouched while still allowing the HID
monitor workflow to run.

## Why This Is Useful

The SmartMonitor HID devices do not fit the normal bitmap-driven display model.
They require:

- theme upload first
- then raw metric/time packets
- internal rendering by the display itself

So a lightweight adapter / overlay model is more realistic than trying to treat
the HID monitor as just another framebuffer-style backend.

## What the Adapter Reuses from Upstream

- main application layout
- configuration flow
- classic theme set
- sensors and scheduler pipeline
- overall project structure

## What the Adapter Overlays

- HID transport
- SmartMonitor runtime logic
- SmartMonitor theme upload flow
- `.dat` themes
- SmartMonitor editor / tools
- SmartMonitor-specific GUI workflow

## Launchers

Use:

```bash
./upstream_hid_adapter/run-upstream-configure.sh
./upstream_hid_adapter/run-upstream-main.sh
```

or directly:

```bash
python3 upstream_hid_adapter/run_upstream_configure.py
python3 upstream_hid_adapter/run_upstream_main.py
```

## Conclusion

This shows that SmartMonitor HID support can be added to the upstream project
through an external adapter/runtime overlay approach, without editing the
original project tree in place.
