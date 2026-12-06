# Python Data Toolkit

A command-line tool for reading CSV and Excel files, optionally cleaning their
rows, and displaying or exporting the result.

## Requirements

- Python 3.14 or newer
- [uv](https://docs.astral.sh/uv/)

## Setup

Clone the repository, change into the project directory, then sync dependencies:

```Shell
uv sync
```

## Usage

Run the tool with an input `.csv` or `.xlsx` file:

```bash
uv run python -m python_data_toolkit samples/sample.csv
```

By default, the result is printed to the terminal. Add any of these flags to
transform the data before it is output:

| Option                            | Description                                              |
| --------------------------------- | -------------------------------------------------------- |
| `--trim`, `-t`                | Trim leading and trailing whitespace from string values. |
| `--remove-duplicates`, `-r`   | Remove duplicate rows.                                   |
| `--remove-empty-rows`, `-e`   | Remove rows with no non-empty values.                    |
| `--output {terminal,csv,excel}` | Select the output format. Defaults to `terminal`.      |
| `--output-path PATH`            | Set the destination when output is `csv` or `excel`. |

For example, clean the included CSV sample and print it:

```bash
uv run python -m python_data_toolkit samples/sample.csv \
  --trim --remove-duplicates --remove-empty-rows
```

The same options work with the included Excel sample:

```bash
uv run python -m python_data_toolkit samples/sample.xlsx \
  --trim --remove-duplicates --remove-empty-rows
```

### Save to a file

Create the destination directory before exporting. The tool does not create
missing output directories automatically.

```bash
mkdir -p outputs

uv run python -m python_data_toolkit samples/sample.csv \
  --trim --remove-duplicates --remove-empty-rows \
  --output csv --output-path outputs/result.csv

uv run python -m python_data_toolkit samples/sample.xlsx \
  --trim --remove-duplicates --remove-empty-rows \
  --output excel --output-path outputs/result.xlsx
```

To see all command-line options:

```bash
uv run python -m python_data_toolkit --help
```

## Input validation

Input files must be readable `.csv` or `.xlsx` files. The first row is treated
as the header; headers must be non-empty and unique, and each data row must
have the same number of columns.

## Project layout

```text
.
├── README.md
├── pyproject.toml
├── uv.lock
├── samples/
│   ├── sample.csv
│   └── sample.xlsx
└── src/
    └── python_data_toolkit/
        ├── __main__.py
        ├── app.py
        ├── config.py
        ├── application/
        │   ├── container.py
        │   ├── options.py
        │   └── runner.py
        ├── cli/
        │   └── parser.py
        ├── factories/
        │   ├── output_factory.py
        │   └── reader_factory.py
        ├── outputs/
        │   ├── terminal_output.py
        │   └── file_output/
        │       ├── csv_writer.py
        │       └── excel_writer.py
        ├── readers/
        │   ├── csv_reader.py
        │   ├── excel_reader.py
        │   ├── file_reader.py
        │   └── row_parser.py
        ├── services/
        │   ├── transformation.py
        │   └── transformations/
        │       ├── duplicates.py
        │       ├── empty_rows.py
        │       ├── pipeline.py
        │       ├── pipeline_factory.py
        │       ├── transformation_factory.py
        │       ├── transformation_strategy.py
        │       └── trim.py
        └── validators/
            ├── data_validator.py
            ├── input_validator.py
            └── output_validator.py
```

Generated files can be saved in `outputs/` (create the directory before use).
