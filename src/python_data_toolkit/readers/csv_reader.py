import csv
from typing import Any, Iterator

from python_data_toolkit.readers.file_reader import FileReaderStrategy
from .row_parser import validate_headers, parse_row


class CSVReader(FileReaderStrategy):
    def read(self, file_path: str) -> Iterator[dict[str, Any]]:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)
            if reader.fieldnames is None:
                raise ValueError("CSV file is empty")

            headers = validate_headers(tuple(reader.fieldnames))

            if headers is None:
                raise ValueError("CSV file is empty")

            for row in reader:
                yield parse_row(tuple(reader.fieldnames), tuple(row.values()))
