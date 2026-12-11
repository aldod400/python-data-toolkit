from pathlib import Path
from collections.abc import Callable

import pytest
from python_data_toolkit.readers.csv_reader import CSVReader

EXTENSION: str = "csv"

CORRECT_RESULT: list[dict[str, str]] = [
    {"Name": "John", "Age": "25", "Email": "john@example.com"},
    {"Name": "Jane", "Age": "30", "Email": "jane@example.com"},
]


def test_csv_reader(create_file: Callable[[str, str], Path]) -> None:
    csv_path: Path = create_file(
        EXTENSION, "Name,Age,Email\nJohn,25,john@example.com\nJane,30,jane@example.com"
    )

    csv_reader = CSVReader()
    result = list(csv_reader.read(csv_path))

    assert result == CORRECT_RESULT


def test_empty_file(create_file: Callable[[str, str], Path]) -> None:
    csv_path: Path = create_file(EXTENSION, "")

    csv_reader = CSVReader()
    with pytest.raises(ValueError, match="CSV file is empty"):
        list(csv_reader.read(csv_path))
