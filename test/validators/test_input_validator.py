from collections.abc import Callable
from pathlib import Path

import pytest
from python_data_toolkit.validators.input_validator import validate_file_path

PARAM_VALUES: list[str] = ["csv", "xlsx"]


def allow_access(path: Path, mode: int) -> bool:
    return True


def deny_access(path: Path, mode: int) -> bool:
    return False


@pytest.mark.parametrize("extension", PARAM_VALUES)
def test_file_not_found(tmp_path: Path, extension: str):
    non_existent_file = tmp_path / f"non_existent.{extension}"
    with pytest.raises(FileNotFoundError):
        validate_file_path(str(non_existent_file))


def test_directory_not_file(tmp_path: Path):
    directory_path = tmp_path / "test_directory"
    directory_path.mkdir()
    with pytest.raises(ValueError):
        validate_file_path(str(directory_path))


def test_unsupported_extension(tmp_path: Path):
    unsupported_file = tmp_path / "test.unsupported"
    unsupported_file.write_text("Test content")
    with pytest.raises(ValueError):
        validate_file_path(str(unsupported_file))


@pytest.mark.parametrize("extension", PARAM_VALUES)
def test_empty_file(create_file: Callable[[str, str], Path], extension: str):
    empty_file = create_file(extension, "")
    with pytest.raises(ValueError):
        validate_file_path(str(empty_file))


@pytest.fixture
def denied_access(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(
        "python_data_toolkit.validators.input_validator.access",
        deny_access,
    )


@pytest.mark.parametrize("extension", PARAM_VALUES)
def test_file_not_accessible(
    create_file: Callable[[str, str], Path], denied_access: None, extension: str
):
    inaccessible_file = create_file(extension, "Test content")
    with pytest.raises(PermissionError):
        validate_file_path(str(inaccessible_file))


@pytest.fixture
def readable_access(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setattr(
        "python_data_toolkit.validators.input_validator.access",
        allow_access,
    )


@pytest.mark.parametrize("extension", PARAM_VALUES)
def test_valid_file(
    create_file: Callable[[str, str], Path],
    readable_access: None,
    extension: str,
):
    valid_file = create_file(extension, "Test content")
    result = validate_file_path(str(valid_file))
    assert result == valid_file.resolve()
