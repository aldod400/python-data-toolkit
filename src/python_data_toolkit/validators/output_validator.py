from pathlib import Path

from python_data_toolkit.factories.output_factory import get_supported_outputs


def validate_output(
    output_type: str,
    output_path: Path | None,
) -> None:
    supported_outputs = get_supported_outputs()

    if output_type not in supported_outputs:
        raise ValueError(f"Unsupported output type: {output_type}")

    if output_type != "terminal" and output_path is None:
        raise ValueError(f"Output path is required for {output_type}")
