import pytest

from python_data_toolkit.readers.row_parser import parse_row

Header = str
Row = tuple[str | int | None, ...]
Headers = tuple[Header, ...]
Expected = dict[Header, str | int | None]

PARAM_NAMES = "headers, row, expected"

PARAM_VALUES: list[tuple[Headers, Row, Expected]] = [
    ((), (), {}),
    (("Name", "Age"), (), {}),
    (
        ("Name", "Age", "Email"),
        ("John", 25, "john@example.com"),
        {"Name": "John", "Age": 25, "Email": "john@example.com"},
    ),
]


@pytest.mark.parametrize(PARAM_NAMES, PARAM_VALUES)
def test_row_parser(
    headers: Headers,
    row: Row,
    expected: Expected,
) -> None:
    assert parse_row(headers, row) == expected
