# upstream-hid-bundle

Portable bundle for running the original `turing-smart-screen-python` project
with SmartMonitor HID support, without modifying the original project tree in
place.

## Bundle Layout

- `overlay/`
  - HID-enabled runtime files from this fork
- `overlay/upstream_hid_adapter/`
  - adapter that builds a temporary merged runtime tree from:
    - the original upstream project
    - the HID overlay in this bundle

## End User Steps

### 1. Download the original upstream project

Download or clone the original project directory, for example:

```bash
git clone https://github.com/mathoudebine/turing-smart-screen-python.git turing-smart-screen-python-main
```

### 2. Download this `upstream_hid_bundle`

Place the bundle next to the original project directory.

Recommended layout:

```text
some-folder/
  turing-smart-screen-python-main/      <- original upstream project
  upstream_hid_bundle/                  <- this bundle
```

### 3. Enter the bundle directory

```bash
cd upstream_hid_bundle
```

### 4. Install the overlay environment

```bash
chmod +x install-bundle.sh
./install-bundle.sh
```

This creates a local virtual environment inside the bundle and installs the
overlay requirements needed for HID SmartMonitor support.

### 5. Start the configurator through the adapter

```bash
./run-configure-with-upstream.sh ../turing-smart-screen-python-main
```

### 6. Choose SmartMonitor HID settings and run

Inside the configurator:

1. choose `SmartMonitor HID (experimental)`
2. choose a `.dat` theme
3. save and run

### 7. Start the monitor directly later

For future direct launches:

```bash
./run-main-with-upstream.sh ../turing-smart-screen-python-main
```

## Quick Command Summary

```bash
cd upstream_hid_bundle
chmod +x install-bundle.sh run-configure-with-upstream.sh run-main-with-upstream.sh
./install-bundle.sh
./run-configure-with-upstream.sh ../turing-smart-screen-python-main
```

## What Happens Internally

The adapter:

1. copies the original upstream project to `/tmp/tsp_upstream_hid_runtime`
2. overlays the HID-specific files from `overlay/`
3. launches the merged runtime tree

This means:

- the original upstream project remains untouched
- the HID monitor can be used through the merged runtime
- upstream classic themes remain available because the merge starts from the
  upstream project

## Included Overlay Content

The overlay contains:

- `configure.py`
- `main.py`
- `smartmonitor-theme-editor.py`
- `install.sh`
- `run-configure.sh`
- `run-monitor.sh`
- `requirements.txt`
- `library/`
- `tools/`
- `res/smartmonitor/`
- `res/themes/*.dat`
- `upstream_hid_adapter/`

## Notes

- This bundle does not patch the original upstream project in place
- It is an external adapter / overlay solution
- The bundle virtual environment is local to `upstream_hid_bundle/venv`

## Support the Project

If you find this project useful, you can support the development with a donation:

TON Wallet:

`UQAnWldcIWfwKUmnJN5kMqW5VY6SuVwTtrnRpDEE_rilh8Qj`

Bitcoin (BTC):

`bc1qelwv8jm2j9pughk5rte0fap2gzvyhtgzwglutf`

Ethereum (ETH):

`0x6Ab5F41A4eF61E6F7517f4D89f759c94500e66e1`

Every donation helps keep the project alive and motivates further development. Thank you!
