from pathlib import Path

from python_data_toolkit.readers.file_reader import FileReaderStrategy

READER_REGISTRY: dict[str, type[FileReaderStrategy]] = {}


def register_reader(extension: str, reader_class: type[FileReaderStrategy]) -> None:
    extension = extension.lower()

    if not extension.startswith(".") or extension == ".":
        raise ValueError(f"Invalid file extension: {extension}")

    if extension in READER_REGISTRY:
        raise ValueError(f"Reader already registered for extension: {extension}")

    READER_REGISTRY[extension] = reader_class


def get_supported_extensions() -> tuple[str, ...]:
    return tuple(READER_REGISTRY.keys())


def create_reader(file_path: Path) -> FileReaderStrategy:
    extension = file_path.suffix.lower()
    reader_class = READER_REGISTRY.get(extension)

    if reader_class is None:
        supported = ", ".join(get_supported_extensions())
        raise ValueError(
            f"Unsupported file type: {extension}. Supported types: {supported}"
        )

    return reader_class()
