# upstream-hid-adapter

Adapter layer for running the original upstream `turing-smart-screen-python`
tree with the SmartMonitor HID support from this fork, without modifying the
upstream project directory in place.

## How It Works

The adapter does not edit the original upstream project folder.

Instead it:

1. takes the original upstream tree
2. creates a temporary runtime copy in `/tmp`
3. overlays the HID-specific files from this fork
4. launches the merged runtime tree

This keeps the original project untouched while still allowing the HID
SmartMonitor stack to run.

## Included Launchers

- `run_upstream_configure.py`
  - builds the merged runtime tree and starts the enhanced configurator
- `run_upstream_main.py`
  - builds the merged runtime tree and starts the monitor runtime

## Default Upstream Path

By default the adapter expects the original project here:

`../turing-smart-screen-python-main`

relative to this repository root.

## Notes

- The merged runtime tree is rebuilt under `/tmp/tsp_upstream_hid_runtime`
- The upstream source tree itself is not modified
- HID support comes from this fork's `library/`, `tools/`, runtime/theme
  modules, editor, and SmartMonitor resource directories
- Original classic themes from upstream remain available because the adapter
  starts from the upstream tree and then overlays HID-specific additions
