"""Standalone SmartMonitor HID prototype package."""

from .client import SmartMonitorClient
from .compiler import ThemeCompiler
from .imgdat import parse_imgdat_file, pack_record_fields, resource_payload_size
from .protocol import ThemeSensorSpec, ThemeWidgetSpec
from .runtime import (
    METRIC_LABELS,
    build_tag_mapping,
    get_runtime_metric_label,
    get_runtime_metric_choices,
    get_theme_runtime_rows,
)
from .theme import ImgDatRecord, ImgDatTheme, ThemeBundle
from .transport import SmartMonitorHidTransport
from .ui import decode_ui_bytes, decode_ui_file, encode_ui_bytes, encode_ui_file, parse_theme_bundle, write_theme_file

__all__ = [
    "METRIC_LABELS",
    "ImgDatRecord",
    "ImgDatTheme",
    "SmartMonitorClient",
    "SmartMonitorHidTransport",
    "ThemeBundle",
    "ThemeCompiler",
    "ThemeSensorSpec",
    "ThemeWidgetSpec",
    "build_tag_mapping",
    "decode_ui_bytes",
    "decode_ui_file",
    "encode_ui_bytes",
    "encode_ui_file",
    "get_runtime_metric_choices",
    "get_runtime_metric_label",
    "get_theme_runtime_rows",
    "pack_record_fields",
    "parse_imgdat_file",
    "parse_theme_bundle",
    "resource_payload_size",
    "write_theme_file",
]
