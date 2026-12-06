import argparse


def parse_arguments():
    parser = argparse.ArgumentParser(
        description="A CLI tool for cleaning and transforming CSV and Excel files."
    )

    parser.add_argument(
        "input_file",
        type=str,
        help="Path to the input CSV or Excel file.",
    )

    parser.add_argument(
        "--trim",
        "-t",
        action="store_true",
        help="Trim whitespace from all string columns.",
    )

    parser.add_argument(
        "--remove-duplicates",
        "-r",
        action="store_true",
        help="Remove duplicate rows from the dataset.",
    )

    parser.add_argument(
        "--remove-empty-rows",
        "-e",
        action="store_true",
        help="Remove completely empty rows.",
    )

    parser.add_argument(
        "--output",
        choices=["terminal", "csv", "excel"],
        default="terminal",
        help="Output format (default: terminal).",
    )

    parser.add_argument(
        "--output-path",
        type=str,
        help="Path for the output file.",
    )

    return parser.parse_args()
