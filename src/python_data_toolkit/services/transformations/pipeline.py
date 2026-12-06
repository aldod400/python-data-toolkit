from python_data_toolkit.services.transformations.transformation_strategy import (
    TransformationStrategy,
)
from typing import Any, Iterator


class TransformationPipeline:
    def __init__(
        self,
        transformations: list[TransformationStrategy],
    ) -> None:
        self.transformations = transformations

    def run(
        self,
        rows: Iterator[dict[str, Any]],
    ) -> Iterator[dict[str, Any]]:
        for transformation in self.transformations:
            rows = transformation.transform(rows)
        return rows
