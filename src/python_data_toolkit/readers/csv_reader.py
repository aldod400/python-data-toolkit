import csv
from pathlib import Path
from typing import Any, Iterator

from python_data_toolkit.readers.file_reader import FileReaderStrategy
from python_data_toolkit.readers.row_parser import parse_row
from python_data_toolkit.validators.data_validator import validate_headers, validate_row


class CSVReader(FileReaderStrategy):
    def read(self, file_path: Path) -> Iterator[dict[str, Any]]:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.reader(file)

            raw_headers = next(reader, None)

            if raw_headers is None:
                raise ValueError("CSV file is empty")

            row = tuple(raw_headers)

            headers = validate_headers(row)

            for row in reader:
                row = tuple(row)
                validate_row(headers, row)
                yield parse_row(headers, row)
