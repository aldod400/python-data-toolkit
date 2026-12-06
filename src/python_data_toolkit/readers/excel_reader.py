from pathlib import Path
from typing import Any, Iterator
from openpyxl import load_workbook

from python_data_toolkit.readers.file_reader import FileReaderStrategy
from python_data_toolkit.readers.row_parser import parse_row
from python_data_toolkit.validators.data_validator import validate_headers, validate_row


class ExcelReader(FileReaderStrategy):
    def read(self, file_path: Path) -> Iterator[dict[str, Any]]:
        workbook = load_workbook(file_path, read_only=True, data_only=True)

        try:
            worksheet = workbook.active

            if worksheet is None:
                raise ValueError("Excel file has no active worksheet")

            rows = worksheet.iter_rows(values_only=True)
            headers = next(rows, None)

            if headers is None:
                raise ValueError("Excel file is empty")

            headers = validate_headers(headers)

            for row in rows:
                validate_row(headers, row)
                yield parse_row(headers, row)

        finally:
            workbook.close()
