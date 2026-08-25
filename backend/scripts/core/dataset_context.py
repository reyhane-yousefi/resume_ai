from __future__ import annotations

from pathlib import Path


class DatasetContext:

    ROOT = Path(__file__).resolve().parents[2]

    DATASET_VERSION = "v1"

    DATASET_PATH = (
        ROOT
        / "data"
        / DATASET_VERSION
    )

    REPORT_PATH = (
        ROOT
        / "reports"
    )

    REPORT_PATH.mkdir(
        parents=True,
        exist_ok=True,
    )