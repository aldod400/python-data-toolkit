from pathlib import Path

from python_data_toolkit.cli.parser import parse_arguments
from python_data_toolkit.application.container import build_container
from python_data_toolkit.application.options import TransformationOptions
from python_data_toolkit.application.runner import run


def main() -> None:
    args = parse_arguments()

    try:
        options = TransformationOptions(
            trim=args.trim,
            remove_duplicates=args.remove_duplicates,
            remove_empty_rows=args.remove_empty_rows,
        )

        container = build_container()

        run(
            input_path=Path(args.input_file),
            options=options,
            output_type=args.output,
            output_path=Path(args.output_path) if args.output_path else None,
            container=container,
        )

    except FileNotFoundError as error:
        print(f"\n❌ Error: {error}")
    except ValueError as error:
        print(f"\n❌ Error: {error}")
    except PermissionError as error:
        print(f"\n❌ Permission denied: {error}")
