from typing import Any


def validate_headers(headers: tuple[Any, ...]) -> tuple[str, ...]:
    headers = tuple(
        str(header).strip() if header is not None else "" for header in headers
    )

    if len(headers) == 0:
        raise ValueError("Headers are empty")

    if not all(headers):
        raise ValueError("Headers contain empty values")

    if len(set(headers)) != len(headers):
        raise ValueError("Headers contain duplicate values")

    return headers


def validate_row(headers: tuple[str, ...], row: tuple[Any, ...]) -> None:
    if len(headers) != len(row):
        raise ValueError("Row columns count does not match headers")
