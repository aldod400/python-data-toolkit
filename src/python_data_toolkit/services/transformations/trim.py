from typing import Any, Iterator
from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)


class TrimTransformation(TransformationStrategy):
    def transform(self, rows: Iterator[dict[str, Any]]) -> Iterator[dict[str, Any]]:
        for row in rows:
            yield {
                key: value.strip() if isinstance(value, str) else value
                for key, value in row.items()
            }
