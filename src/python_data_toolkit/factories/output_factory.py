from pathlib import Path
from collections.abc import Callable

from python_data_toolkit.outputs.output_strategy import OutputStrategy

OUTPUT_REGISTRY: dict[str, Callable[..., OutputStrategy]] = {}


def register_output(name: str, output_class: type[OutputStrategy]) -> None:
    name = name.strip().lower()

    if not name:
        raise ValueError("Output name cannot be empty")

    if name in OUTPUT_REGISTRY:
        raise ValueError(f"Output already registered: {name}")

    OUTPUT_REGISTRY[name] = output_class


def get_supported_outputs() -> tuple[str, ...]:
    return tuple(OUTPUT_REGISTRY.keys())


def create_output(
    name: str,
    output_path: Path | None = None,
) -> OutputStrategy:
    name = name.strip().lower()
    output_class = OUTPUT_REGISTRY.get(name)

    if output_class is None:
        supported = ", ".join(get_supported_outputs())
        raise ValueError(
            f"Unsupported output type: {name}. Supported types: {supported}"
        )

    if name == "terminal":
        return output_class()

    return output_class(output_path)
