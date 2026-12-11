from openpyxl import Workbook
import pytest
from pathlib import Path
from typing import Callable


@pytest.fixture
def create_file(tmp_path: Path) -> Callable[[str, str], Path]:
    def _create_file(extension: str, content: str = "Test content") -> Path:
        file = tmp_path / f"test.{extension}"
        file.write_text(content)
        return file

    return _create_file


@pytest.fixture
def create_excel_file(tmp_path: Path) -> Callable[[str, list[list[str | int]]], Path]:
    def create_excel_file(file_name: str, file_content: list[list[str | int]]) -> Path:
        path: Path = tmp_path / file_name
        workbook = Workbook()
        sheet = workbook.active
        assert sheet is not None

        for row in file_content:
            sheet.append(list(row))

        workbook.save(path)
        return path

    return create_excel_file
