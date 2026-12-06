from typing import Any


def parse_row(headers: tuple[str, ...], row: tuple[Any, ...]) -> dict[str, Any]:
    return dict(zip(headers, row))
