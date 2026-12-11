from pathlib import Path
from collections.abc import Callable
import pytest
from python_data_toolkit.readers.excel_reader import ExcelReader

FILE_NAME: str = "test.xlsx"


CORRECT_RESULT: list[dict[str, str]] = [
    {"Name": "John", "Age": "25", "Email": "john@example.com"},
    {"Name": "Jane", "Age": "30", "Email": "jane@example.com"},
]

FILE_CONTENT: list[list[str | int]] = [
    ["Name", "Age", "Email"],
    ["John", "25", "john@example.com"],
    ["Jane", "30", "jane@example.com"],
]


def test_excel_reader(
    create_excel_file: Callable[[str, list[list[str | int]]], Path],
) -> None:
    excel_path: Path = create_excel_file(
        FILE_NAME,
        FILE_CONTENT,
    )

    excel_reader = ExcelReader()
    result = list(excel_reader.read(excel_path))

    assert result == CORRECT_RESULT


def test_empty_file(
    create_excel_file: Callable[[str, list[list[str | int]]], Path],
) -> None:
    excel_path: Path = create_excel_file(FILE_NAME, [])

    excel_reader = ExcelReader()
    with pytest.raises(ValueError, match="Excel file is empty"):
        list(excel_reader.read(excel_path))
