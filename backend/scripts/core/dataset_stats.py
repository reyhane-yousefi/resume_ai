from dataclasses import dataclass


@dataclass(slots=True)
class DatasetStats:

    scanned_files: int = 0

    updated_files: int = 0

    skipped_files: int = 0

    validation_errors: int = 0

    error_files: int = 0