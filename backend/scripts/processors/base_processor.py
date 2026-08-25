from __future__ import annotations

from abc import ABC
from abc import abstractmethod
from pathlib import Path
from typing import Any


class BaseProcessor(ABC):
    """
    Base class for all dataset processors.
    """

    @abstractmethod
    def can_process(
        self,
        file_path: Path,
    ) -> bool:
        """
        Returns True if this processor
        is responsible for this file.
        """
        raise NotImplementedError

    @abstractmethod
    def process(
        self,
        data: Any,
    ) -> bool:
        """
        Process dataset.

        Returns:
            True if modified.
        """
        raise NotImplementedError