from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)
from typing import Any, Iterator


class FakeTransformation(TransformationStrategy):
    def __init__(
        self,
        output: list[dict[str, Any]],
    ) -> None:
        self.output = output
        self.received_rows: list[dict[str, Any]] = []

    def transform(self, rows: Iterator[dict[str, Any]]) -> Iterator[dict[str, Any]]:
        for row in rows:
            self.received_rows.append(row)
        yield from self.output
