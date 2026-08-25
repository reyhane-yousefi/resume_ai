from pathlib import Path
from typing import Any

from .base_processor import BaseProcessor


class GenericProcessor(BaseProcessor):

    def can_process(
        self,
        file_path: Path,
    ) -> bool:

        return True

    def process(
        self,
        data: Any,
    ) -> bool:

        return False