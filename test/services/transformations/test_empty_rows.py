from python_data_toolkit.services.transformations.empty_rows import (
    EmptyRowsTransformation,
)
import pytest

Row = dict[str, str | int | None]

PARAM_NAMES = "rows, expected"
PARAM_VALUES: list[tuple[list[Row], list[Row]]] = [
    ([], []),
    ([{}], []),
    ([{"name": "", "age": None}], []),
    ([{"name": "Alice", "age": 30}], [{"name": "Alice", "age": 30}]),
    ([{"name": "   ", "age": 40}], [{"name": "   ", "age": 40}]),
    ([{"name": "", "age": 0}], [{"name": "", "age": 0}]),
    ([{"name": "", "active": False}], [{"name": "", "active": False}]),
]


@pytest.mark.parametrize(PARAM_NAMES, PARAM_VALUES)
def test_empty_rows(rows: list[Row], expected: list[Row]):
    transformation = EmptyRowsTransformation()
    output = list(transformation.transform(iter(rows)))
    assert output == expected
