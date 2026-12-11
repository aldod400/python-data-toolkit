from python_data_toolkit.services.transformations.pipeline import TransformationPipeline
from fake_transformation import FakeTransformation

import pytest

Rows = list[dict[str, int]]

PARAM_NAMES = "transformations, input_rows, expected, expected_received"

PARAM_VALUES: list[
    tuple[
        list[FakeTransformation],
        Rows,
        Rows,
        list[Rows],
    ]
] = [
    ([], [], [], []),
    (
        [FakeTransformation([{"step": 1}])],
        [{"step": 1}],
        [{"step": 1}],
        [[{"step": 1}]],
    ),
    (
        [
            FakeTransformation([{"step": 1}]),
            FakeTransformation([{"step": 2}]),
        ],
        [{"step": 1}, {"step": 2}],
        [{"step": 2}],
        [
            [{"step": 1}, {"step": 2}],
            [{"step": 1}],
        ],
    ),
]


@pytest.mark.parametrize(PARAM_NAMES, PARAM_VALUES)
def test_transformation_pipeline(
    transformations: list[FakeTransformation],
    input_rows: Rows,
    expected: Rows,
    expected_received: list[Rows],
) -> None:
    pipeline = TransformationPipeline(transformations)

    result = list(pipeline.run(iter(input_rows)))

    assert [t.received_rows for t in transformations] == expected_received
    assert result == expected
