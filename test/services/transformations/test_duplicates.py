import pytest
from python_data_toolkit.services.transformations.duplicates import (
    DuplicateRowsTransformation,
)

Row = dict[str, str | int | None]

PARAM_NAMES = "rows, expected"
PARAM_VALUES: list[tuple[list[Row], list[Row]]] = [
    ([], []),
    ([{"name": "Alice"}], [{"name": "Alice"}]),
    ([{"name": "Alice"}, {"name": "Alice"}], [{"name": "Alice"}]),
    (
        [{"name": "Alice"}, {"name": "Bob"}, {"name": "Alice"}],
        [{"name": "Alice"}, {"name": "Bob"}],
    ),
    (
        [{"name": "Alice", "age": 30}, {"name": "Alice", "age": 31}],
        [{"name": "Alice", "age": 30}, {"name": "Alice", "age": 31}],
    ),
    ([{"a": None}, {"a": None}], [{"a": None}]),
    # whitespace and case are significant
    ([{"name": "Alice"}, {"name": "Alice "}], [{"name": "Alice"}, {"name": "Alice "}]),
    ([{"name": "Alice"}, {"name": "alice"}], [{"name": "Alice"}, {"name": "alice"}]),
]


@pytest.mark.parametrize(PARAM_NAMES, PARAM_VALUES)
def test_duplicates(rows: list[Row], expected: list[Row]):
    output = list(DuplicateRowsTransformation().transform(iter(rows)))
    assert output == expected


def test_keeps_first_occurrence_order():
    rows = [{"id": 2}, {"id": 1}, {"id": 2}, {"id": 3}, {"id": 1}]
    output = list(DuplicateRowsTransformation().transform(iter(rows)))
    assert output == [{"id": 2}, {"id": 1}, {"id": 3}]
