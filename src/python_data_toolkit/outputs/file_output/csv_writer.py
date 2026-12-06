import csv
from itertools import chain
from pathlib import Path
from typing import Any, Iterator
from python_data_toolkit.outputs.output_strategy import OutputStrategy


class CSVWriter(OutputStrategy):
    def __init__(self, output_file: Path):
        self.output_file = output_file

    def output(self, rows: Iterator[dict[str, Any]]) -> None:
        first_row = next(rows, None)

        if first_row is None:
            print("No data to write.")
            return

        fieldnames = list(first_row.keys())
        rows = chain([first_row], rows)

        with self.output_file.open(
            mode="w",
            newline="",
            encoding="utf-8",
        ) as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(rows)
