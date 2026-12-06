from typing import Any, Iterator, Protocol


class TransformationStrategy(Protocol):
    def transform(
        self,
        rows: Iterator[dict[str, Any]],
    ) -> Iterator[dict[str, Any]]: ...