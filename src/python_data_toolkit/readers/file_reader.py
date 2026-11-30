from typing import Any, Protocol, Iterator


class FileReaderStrategy(Protocol):
    def read(self, file_path: str) -> Iterator[dict[str, Any]]: ...
