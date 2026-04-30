from __future__ import annotations

from pathlib import Path

from ._bridge import import_project_module
from .theme import ThemeBundle
from .ui import write_theme_file


class ThemeCompiler:
    """Compiler facade for `.ui` -> `img.dat` work."""

    def compile_ui_file(self, ui_path: str | Path) -> bytes:
        module = import_project_module("library.smartmonitor_compile")
        return module.compile_theme_file(ui_path)

    def compile_theme_bundle(self, bundle: ThemeBundle) -> bytes:
        from tempfile import NamedTemporaryFile

        with NamedTemporaryFile(suffix=".ui", delete=False) as temp_file:
            temp_path = Path(temp_file.name)
        try:
            write_theme_file(temp_path, bundle)
            return self.compile_ui_file(temp_path)
        finally:
            temp_path.unlink(missing_ok=True)

    def compile_ui_to_file(self, ui_path: str | Path, output_path: str | Path) -> Path:
        output_path = Path(output_path)
        output_path.write_bytes(self.compile_ui_file(ui_path))
        return output_path
