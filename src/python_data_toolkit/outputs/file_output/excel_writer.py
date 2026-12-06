from pathlib import Path
from typing import Any, Iterator

from openpyxl import Workbook

from python_data_toolkit.outputs.output_strategy import OutputStrategy


class ExcelWriter(OutputStrategy):
    def __init__(self, output_path: Path):
        self.output_path = output_path

    def output(self, rows: Iterator[dict[str, Any]]) -> None:
        first_row = next(rows, None)

        if first_row is None:
            print("No data to write.")
            return

        workbook = Workbook()
        worksheet = workbook.active
        if worksheet is None:
            worksheet = workbook.create_sheet()

        headers = list(first_row.keys())
        worksheet.append(headers)

        worksheet.append(list(first_row.values()))

        for row in rows:
            worksheet.append([row.get(header) for header in headers])

        workbook.save(self.output_path)
        workbook.close()

        print(f"Data written to {self.output_path}")
