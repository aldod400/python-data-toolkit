import pytest
from python_data_toolkit.services.transformations.trim import TrimTransformation

Row = dict[str, str | int | None]

PARAM_NAMES = "rows, expected"
PARAM_VALUES: list[tuple[list[Row], list[Row]]] = [
    ([], []),
    ([{}], [{}]),
    ([{"name": "  Alice  "}], [{"name": "Alice"}]),
    ([{"name": "\tAlice\n"}], [{"name": "Alice"}]),
    ([{"name": "   "}], [{"name": ""}]),
    ([{"name": "Al  ice"}], [{"name": "Al  ice"}]),
    ([{"name": " A ", "age": 30, "x": None}], [{"name": "A", "age": 30, "x": None}]),
    ([{"a": " 1 "}, {"a": " 2 "}], [{"a": "1"}, {"a": "2"}]),
]


@pytest.mark.parametrize(PARAM_NAMES, PARAM_VALUES)
def test_trim(rows: list[Row], expected: list[Row]):
    output = list(TrimTransformation().transform(iter(rows)))
    assert output == expected


def test_trim_does_not_mutate_input():
    row: Row = {"name": " Alice "}
    list(TrimTransformation().transform(iter([row])))
    assert row == {"name": " Alice "}
