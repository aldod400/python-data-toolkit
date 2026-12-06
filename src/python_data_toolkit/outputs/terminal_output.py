from typing import Any, Iterator

from python_data_toolkit.outputs.output_strategy import OutputStrategy


class TerminalOutput(OutputStrategy):
    def output(self, rows: Iterator[dict[str, Any]]) -> None:
        data_rows = list(rows)

        if not data_rows:
            print("No data to display.")
            return

        headers = list(data_rows[0].keys())

        column_widths = {
            header: max(
                len(header),
                max(len(str(row.get(header, ""))) for row in data_rows),
            )
            for header in headers
        }

        header_line = " | ".join(
            header.ljust(column_widths[header]) for header in headers
        )

        separator = "-+-".join("-" * column_widths[header] for header in headers)

        print(header_line)
        print(separator)

        for row in data_rows:
            print(
                " | ".join(
                    str(row.get(header, "")).ljust(column_widths[header])
                    for header in headers
                )
            )
