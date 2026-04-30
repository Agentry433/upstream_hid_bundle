from __future__ import annotations

from pathlib import Path

from ._bridge import import_project_module
from .theme import ImgDatRecord, ImgDatTheme


def parse_imgdat_file(path: str | Path) -> ImgDatTheme:
    module = import_project_module("library.smartmonitor_imgdat")
    parsed = module.parse_imgdat_file(path)
    return ImgDatTheme(
        path=parsed.path,
        slot_count=int(parsed.slot_count),
        slot_size=int(parsed.slot_size),
        records=[
            ImgDatRecord(
                index=int(record.index),
                offset=int(record.offset),
                record_type=int(record.record_type),
                record_type_name=record.record_type_name,
                raw_hex=record.raw_hex,
                fields=dict(record.fields),
            )
            for record in parsed.records
        ],
    )


def pack_record_fields(record_type: int, fields: dict) -> bytes:
    module = import_project_module("library.smartmonitor_imgdat")
    return module.pack_record_fields(record_type, fields)


def resource_payload_size(record: ImgDatRecord) -> int | None:
    module = import_project_module("library.smartmonitor_imgdat")
    project_record = module.SmartMonitorImgDatRecord(
        index=record.index,
        offset=record.offset,
        record_type=record.record_type,
        record_type_name=record.record_type_name,
        raw_hex=record.raw_hex,
        fields=dict(record.fields),
    )
    return module.resource_payload_size(project_record)
