
from typing import Any, Iterator
from python_data_toolkit.application.options import TransformationOptions


def transform_rows(
    rows: Iterator[dict[str, Any]],
    options: TransformationOptions,
) -> Iterator[dict[str, Any]]: ...
