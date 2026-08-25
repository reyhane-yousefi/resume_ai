from __future__ import annotations

from pathlib import Path

from scripts.processors import (
    AliasProcessor,
    GenericProcessor,
    RoleProcessor,
    SkillProcessor,
)

from .dataset_context import DatasetContext
from .dataset_io import DatasetIO
from .dataset_stats import DatasetStats
from .dataset_validator import DatasetValidator


class DatasetManager:

    def __init__(self):

        self.context = DatasetContext()

        self.stats = DatasetStats()

        self.io = DatasetIO()

        self.validator = DatasetValidator()

        self.processors = [

            RoleProcessor(),

            SkillProcessor(),

            AliasProcessor(),

            GenericProcessor(),

        ]

    def run(self):

        self.print_header()

        files = self.io.dataset_files()

        for file in files:

            self.process_file(file)

        self.print_summary()

    def process_file(
        self,
        file_path: Path,
    ):

        self.stats.scanned_files += 1

        data = self.io.load_json(
            file_path
        )

        if data is None:

            self.stats.skipped_files += 1

            return

        processor = self.get_processor(
            file_path
        )

        changed = processor.process(
            data
        )

        valid = self.validator.validate(
            file_path,
            data,
        )

        if not valid:

            self.stats.validation_errors += 1

            return

        if changed:

            self.io.save_json(
                file_path,
                data,
            )

            self.stats.updated_files += 1

            print(
                f"[UPDATED] "
                f"{file_path.relative_to(self.context.DATASET_PATH)}"
            )

        else:

            self.stats.skipped_files += 1

    def get_processor(
        self,
        file_path: Path,
    ):

        for processor in self.processors:

            if processor.can_process(
                file_path
            ):

                return processor

        return GenericProcessor()

    def print_header(self):

        print()

        print("=" * 50)

        print(
            "Resume AI Dataset Manager"
        )

        print("=" * 50)

        print()

    def print_summary(self):

        print()

        print("-" * 50)

        print(
            f"Scanned            : "
            f"{self.stats.scanned_files}"
        )

        print(
            f"Updated            : "
            f"{self.stats.updated_files}"
        )

        print(
            f"Skipped            : "
            f"{self.stats.skipped_files}"
        )

        print(
            f"Validation Errors  : "
            f"{self.stats.validation_errors}"
        )

        print(
            f"Errors             : "
            f"{self.stats.error_files}"
        )

        print("-" * 50)

        print()