from __future__ import annotations

from pathlib import Path

from ._bridge import import_project_module
from .theme import (
    FontSpec,
    Geometry,
    SensorSpec,
    StartupPicSpec,
    StyleSpec,
    Theme,
    ThemeBundle,
    Widget,
    WidgetParent,
)


def decode_ui_bytes(data: bytes) -> bytes:
    module = import_project_module("library.smartmonitor_ui")
    return module.decode_ui_bytes(data)


def encode_ui_bytes(data: bytes) -> bytes:
    module = import_project_module("library.smartmonitor_ui")
    return module.encode_ui_bytes(data)


def decode_ui_file(path: str | Path) -> bytes:
    module = import_project_module("library.smartmonitor_ui")
    return module.decode_ui_file(path)


def encode_ui_file(path: str | Path, xml_text: str) -> None:
    module = import_project_module("library.smartmonitor_ui")
    module.encode_ui_file(path, xml_text)


def _geometry_from_project(obj) -> Geometry:
    return Geometry(x=int(obj.x), y=int(obj.y), width=int(obj.width), height=int(obj.height))


def _font_from_project(obj) -> FontSpec | None:
    if obj is None:
        return None
    return FontSpec(
        text=obj.text,
        name=obj.name,
        color_raw=obj.color_raw,
        color=int(obj.color),
        size=int(obj.size),
        bold_value=int(obj.bold_value),
        italic_value=int(obj.italic_value),
        bold=bool(obj.bold),
        italic=bool(obj.italic),
    )


def _sensor_from_project(obj) -> SensorSpec | None:
    if obj is None:
        return None
    return SensorSpec(
        fast_sensor=int(obj.fast_sensor),
        sensor_type_name=obj.sensor_type_name,
        sensor_name=obj.sensor_name,
        reading_name=obj.reading_name,
        is_div_1204=bool(obj.is_div_1204),
    )


def _style_from_project(obj) -> StyleSpec | None:
    if obj is None:
        return None
    return StyleSpec(
        show_type=int(obj.show_type),
        bg_color_raw=obj.bg_color_raw,
        bg_color=int(obj.bg_color),
        fg_color_raw=obj.fg_color_raw,
        fg_color=int(obj.fg_color),
        frame_color_raw=obj.frame_color_raw,
        frame_color=int(obj.frame_color),
        bg_image_path=obj.bg_image_path,
        fg_image_path=obj.fg_image_path,
    )


def _widget_parent_from_project(obj) -> WidgetParent:
    return WidgetParent(
        object_name=obj.object_name,
        widget_type=int(obj.widget_type),
        geometry=_geometry_from_project(obj.geometry),
        background_type=int(obj.background_type),
        background_color_raw=obj.background_color_raw,
        background_color=int(obj.background_color),
        background_image_path=obj.background_image_path,
        image_delay=int(obj.image_delay),
        raw_fields=dict(obj.raw_fields),
    )


def _widget_from_project(obj) -> Widget:
    return Widget(
        global_id=int(obj.global_id),
        same_type_id=int(obj.same_type_id),
        parent_name=obj.parent_name,
        object_name=obj.object_name,
        widget_type=int(obj.widget_type),
        geometry=_geometry_from_project(obj.geometry),
        font=_font_from_project(obj.font),
        style=_style_from_project(obj.style),
        sensor=_sensor_from_project(obj.sensor),
        datetime_format=obj.datetime_format,
        raw_fields=dict(obj.raw_fields),
    )


def _geometry_to_project(module, obj: Geometry):
    return module.Geometry(x=obj.x, y=obj.y, width=obj.width, height=obj.height)


def _font_to_project(module, obj: FontSpec | None):
    if obj is None:
        return None
    return module.FontSpec(
        text=obj.text,
        name=obj.name,
        color_raw=obj.color_raw,
        color=obj.color,
        size=obj.size,
        bold_value=obj.bold_value,
        italic_value=obj.italic_value,
        bold=obj.bold,
        italic=obj.italic,
    )


def _sensor_to_project(module, obj: SensorSpec | None):
    if obj is None:
        return None
    return module.SensorSpec(
        fast_sensor=obj.fast_sensor,
        sensor_type_name=obj.sensor_type_name,
        sensor_name=obj.sensor_name,
        reading_name=obj.reading_name,
        is_div_1204=obj.is_div_1204,
    )


def _style_to_project(module, obj: StyleSpec | None):
    if obj is None:
        return None
    return module.StyleSpec(
        show_type=obj.show_type,
        bg_color_raw=obj.bg_color_raw,
        bg_color=obj.bg_color,
        fg_color_raw=obj.fg_color_raw,
        fg_color=obj.fg_color,
        frame_color_raw=obj.frame_color_raw,
        frame_color=obj.frame_color,
        bg_image_path=obj.bg_image_path,
        fg_image_path=obj.fg_image_path,
    )


def parse_theme_bundle(ui_path: str | Path) -> ThemeBundle:
    module = import_project_module("library.smartmonitor_ui")
    bundle = module.parse_theme_bundle(ui_path)
    return ThemeBundle(
        ui_path=bundle.ui_path,
        base_dir=bundle.base_dir,
        theme=Theme(
            path=bundle.theme.path,
            widget_parents=[_widget_parent_from_project(item) for item in bundle.theme.widget_parents],
            widgets=[_widget_from_project(item) for item in bundle.theme.widgets],
        ),
        startup_pic=(
            None
            if bundle.startup_pic is None
            else StartupPicSpec(
                path=bundle.startup_pic.path,
                total_ms=int(bundle.startup_pic.total_ms),
                delay_ms=int(bundle.startup_pic.delay_ms),
                bg_color_raw=bundle.startup_pic.bg_color_raw,
                bg_color=int(bundle.startup_pic.bg_color),
            )
        ),
    )


def write_theme_file(path: str | Path, bundle: ThemeBundle) -> None:
    module = import_project_module("library.smartmonitor_ui")
    project_bundle = module.SmartMonitorThemeBundle(
        ui_path=bundle.ui_path,
        base_dir=bundle.base_dir,
        theme=module.SmartMonitorTheme(
            path=bundle.theme.path,
            widget_parents=[
                module.WidgetParent(
                    object_name=item.object_name,
                    widget_type=item.widget_type,
                    geometry=_geometry_to_project(module, item.geometry),
                    background_type=item.background_type,
                    background_color_raw=item.background_color_raw,
                    background_color=item.background_color,
                    background_image_path=item.background_image_path,
                    image_delay=item.image_delay,
                    raw_fields=dict(item.raw_fields),
                )
                for item in bundle.theme.widget_parents
            ],
            widgets=[
                module.Widget(
                    global_id=item.global_id,
                    same_type_id=item.same_type_id,
                    parent_name=item.parent_name,
                    object_name=item.object_name,
                    widget_type=item.widget_type,
                    geometry=_geometry_to_project(module, item.geometry),
                    font=_font_to_project(module, item.font),
                    style=_style_to_project(module, item.style),
                    sensor=_sensor_to_project(module, item.sensor),
                    datetime_format=item.datetime_format,
                    raw_fields=dict(item.raw_fields),
                )
                for item in bundle.theme.widgets
            ],
        ),
        startup_pic=(
            None
            if bundle.startup_pic is None
            else module.StartupPicSpec(
                path=bundle.startup_pic.path,
                total_ms=bundle.startup_pic.total_ms,
                delay_ms=bundle.startup_pic.delay_ms,
                bg_color_raw=bundle.startup_pic.bg_color_raw,
                bg_color=bundle.startup_pic.bg_color,
            )
        ),
    )
    module.write_theme_file(path, project_bundle.theme)
