from typing import Any, Protocol, Iterator
from pathlib import Path


class FileReaderStrategy(Protocol):
    def read(self, file_path: Path) -> Iterator[dict[str, Any]]: ...
