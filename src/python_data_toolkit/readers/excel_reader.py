from typing import Any, Iterator
from openpyxl import load_workbook

from python_data_toolkit.readers.file_reader import FileReaderStrategy


class ExcelReader(FileReaderStrategy):
    def read(self, file_path: str) -> Iterator[dict[str, Any]]:
        workbook = load_workbook(file_path, read_only=True, data_only=True)

        try:
            worksheet = workbook.active

            assert worksheet is not None
            rows = worksheet.iter_rows(values_only=True)

            headers = next(rows, None)

            if headers is None:
                raise ValueError("Excel file is empty")

            headers = [str(header) for header in headers]

            for row in rows:
                yield dict(zip(headers, row))

        finally:
            workbook.close()
