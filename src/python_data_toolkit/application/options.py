from dataclasses import dataclass


@dataclass
class TransformationOptions:
    trim: bool = False
    remove_duplicates: bool = False
    remove_empty_rows: bool = False
