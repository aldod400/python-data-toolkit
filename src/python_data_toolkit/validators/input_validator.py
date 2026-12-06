from pathlib import Path
from os import R_OK, access
from python_data_toolkit.config import SUPPORTED_EXTENSIONS


def validate_file_path(file_path: str) -> Path:
    path = Path(file_path).resolve()

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    if not path.is_file():
        raise ValueError(f"Path is not a file: {path}")

    if path.suffix.lower() not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            f"Unsupported file type: {path.suffix}. Supported types are {', '.join(SUPPORTED_EXTENSIONS)}"
        )

    if not access(path, R_OK):
        raise PermissionError(f"File is not readable: {path}")
    
    if path.stat().st_size == 0:
        raise ValueError(f"File is empty: {path}")

    return path
