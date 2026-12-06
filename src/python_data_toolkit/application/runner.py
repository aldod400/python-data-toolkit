from pathlib import Path
from typing import Any, Iterator
from python_data_toolkit.application.container import ApplicationContainer
from python_data_toolkit.readers.file_reader import FileReaderStrategy
from .options import TransformationOptions


def run(
    input_path: Path,
    options: TransformationOptions,
    output_type: str,
    output_path: Path | None,
    container: ApplicationContainer,
) -> None:
    validated_path = container.input_validator(str(input_path))

    reader: FileReaderStrategy = container.reader_factory(validated_path)
    rows: Iterator[dict[str, Any]] = reader.read(validated_path)

    pipeline = container.transformation_pipeline_factory(options)
    transformed_rows = pipeline.run(rows)

    container.output_validator(output_type, output_path)

    output = container.output_strategy_factory(output_type, output_path)
    output.output(transformed_rows)
