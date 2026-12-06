from typing import Any, Iterator

from .transformation_strategy import TransformationStrategy


class EmptyRowsTransformation(TransformationStrategy):
    def transform(self, rows: Iterator[dict[str, Any]]) -> Iterator[dict[str, Any]]:
        for row in rows:
            if any(
                value is not None
                and (not isinstance(value, str) or value.strip() != "")
                for value in row.values()
            ):
                yield row
