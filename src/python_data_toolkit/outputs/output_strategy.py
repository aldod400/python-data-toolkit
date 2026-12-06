from typing import Any, Iterator, Protocol


class OutputStrategy(Protocol):
    def output(self, rows: Iterator[dict[str, Any]]) -> None: ...