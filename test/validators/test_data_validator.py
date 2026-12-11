import pytest

from python_data_toolkit.validators.data_validator import validate_headers, validate_row

VALID_HEADER: tuple[str, ...] = ("Name", "Age", "Email")


def test_validate_headers_valid():
    headers = VALID_HEADER
    validated_headers = validate_headers(headers)
    assert validated_headers == headers


def test_empty_headers():
    headers = ()
    with pytest.raises(ValueError, match="Headers are empty"):
        validate_headers(headers)


def test_headers_contain_empty_values():
    headers = ("Name", "", "Email")
    with pytest.raises(ValueError, match="Headers contain empty values"):
        validate_headers(headers)


def test_headers_with_duplicate_values():
    headers = ("Name", "Age", "Name")
    with pytest.raises(ValueError, match="Headers contain duplicate values"):
        validate_headers(headers)


def test_headers_with_special_characters():
    headers = ("First_Name", "E-mail", "Age#")
    validated_headers = validate_headers(headers)
    assert validated_headers == ("First_Name", "E-mail", "Age#")


def test_headers_none():
    headers = None
    with pytest.raises(TypeError):
        validate_headers(headers)  # type: ignore


def test_headers_only_spaces():
    headers = ("  ", "  ", "")
    with pytest.raises(ValueError, match="Headers contain empty values"):
        validate_headers(headers)


def test_headers_numbers():
    headers = (1123, 22, 13)

    validate_header = validate_headers(headers)

    assert validate_header == ("1123", "22", "13")


def test_headers_with_dublicate_and_spaces():
    headers = ("Name", "  Name  ")

    with pytest.raises(ValueError, match="Headers contain duplicate values"):
        validate_headers(headers)


def test_validate_row_valid():
    row: tuple[str, ...] = ("John", "25", "john@example.com")
    assert validate_row(VALID_HEADER, row) is None


def test_validate_row_not_equal_header():
    row: tuple[str, ...] = ("John", "25", "john@example.com", "Extra")
    with pytest.raises(ValueError, match="Row columns count does not match headers"):
        validate_row(VALID_HEADER, row)


def test_empty_data_in_validation_row():
    with pytest.raises(TypeError):
        validate_row(None, None)  # type: ignore


def test_list_row_validation():
    row = ["John", "25", "john@example.com"]
    assert validate_row(VALID_HEADER, row) is None  # type: ignore
