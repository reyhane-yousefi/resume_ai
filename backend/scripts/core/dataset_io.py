from __future__ import annotations

import json

from pathlib import Path

from .dataset_context import DatasetContext


class DatasetIO:

    @staticmethod
    def dataset_files():

        return sorted(

            DatasetContext.DATASET_PATH.rglob(
                "*.json"
            )

        )

    @staticmethod
    def load_json(
        file_path: Path,
    ):

        content = file_path.read_text(
            encoding="utf-8"
        ).strip()

        if not content:

            return None

        return json.loads(content)

    @staticmethod
    def save_json(
        file_path: Path,
        data,
    ):

        file_path.write_text(

            json.dumps(
                data,
                indent=4,
                ensure_ascii=False,
            ),

            encoding="utf-8",
        )