import csv
from typing import Any, Iterator

from python_data_toolkit.readers.file_reader import FileReaderStrategy


class CSVReader(FileReaderStrategy):
    def read(self, file_path: str) -> Iterator[dict[str, Any]]:
        with open(file_path, "r", newline="", encoding="utf-8") as file:
            reader = csv.DictReader(file)

            for row in reader:
                yield row
