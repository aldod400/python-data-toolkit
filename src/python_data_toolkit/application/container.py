from collections.abc import Callable
from pathlib import Path

from python_data_toolkit.application.options import TransformationOptions
from python_data_toolkit.factories.reader_factory import (
    register_reader,
    create_reader,
)
from python_data_toolkit.outputs.file_output.csv_writer import CSVWriter
from python_data_toolkit.outputs.file_output.excel_writer import ExcelWriter
from python_data_toolkit.outputs.output_strategy import OutputStrategy
from python_data_toolkit.outputs.terminal_output import TerminalOutput
from python_data_toolkit.readers.csv_reader import CSVReader
from python_data_toolkit.readers.excel_reader import ExcelReader
from python_data_toolkit.readers.file_reader import FileReaderStrategy
from python_data_toolkit.services.transformations.pipeline import TransformationPipeline
from python_data_toolkit.services.transformations.pipeline_factory import (
    create_pipeline,
)
from python_data_toolkit.validators.input_validator import validate_file_path
from python_data_toolkit.services.transformations.transformation_factory import (
    register_transformation,
)
from python_data_toolkit.services.transformations.trim import TrimTransformation
from python_data_toolkit.services.transformations.empty_rows import (
    EmptyRowsTransformation,
)
from python_data_toolkit.services.transformations.duplicates import (
    DuplicateRowsTransformation,
)
from python_data_toolkit.factories.output_factory import create_output, register_output
from python_data_toolkit.validators.output_validator import validate_output


class ApplicationContainer:

    def __init__(
        self,
        reader_factory: Callable[[Path], FileReaderStrategy],
        input_validator: Callable[[str], Path],
        transformation_pipeline_factory: Callable[
            [TransformationOptions], TransformationPipeline
        ],
        output_validator: Callable[[str, Path | None], None],
        output_strategy_factory: Callable[[str, Path | None], OutputStrategy],
    ):
        self.reader_factory = reader_factory
        self.input_validator = input_validator
        self.transformation_pipeline_factory = transformation_pipeline_factory
        self.output_validator = output_validator
        self.output_strategy_factory = output_strategy_factory


def build_container() -> ApplicationContainer:
    register_reader(".csv", CSVReader)
    register_reader(".xlsx", ExcelReader)
    register_transformation("trim", TrimTransformation)
    register_transformation("remove_empty_rows", EmptyRowsTransformation)
    register_transformation("remove_duplicates", DuplicateRowsTransformation)
    register_output("terminal", TerminalOutput)
    register_output("csv", CSVWriter)
    register_output("excel", ExcelWriter)

    return ApplicationContainer(
        reader_factory=create_reader,
        input_validator=validate_file_path,
        transformation_pipeline_factory=create_pipeline,
        output_validator=validate_output,
        output_strategy_factory=create_output,
    )
