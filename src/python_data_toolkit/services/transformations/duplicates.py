from typing import Any, Iterator

from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)


class DuplicateRowsTransformation(TransformationStrategy):
    def transform(self, rows: Iterator[dict[str, Any]]) -> Iterator[dict[str, Any]]:
        seen: set[tuple[tuple[str, Any], ...]] = set()
        for row in rows:
            row_tuple = tuple(row.items())
            if row_tuple not in seen:
                seen.add(row_tuple)
                yield row
