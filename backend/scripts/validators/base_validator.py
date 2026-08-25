from __future__ import annotations

from abc import ABC
from abc import abstractmethod

from pathlib import Path
from typing import Any


class BaseValidator(ABC):

    @abstractmethod
    def can_validate(
        self,
        file_path: Path,
    ) -> bool:
        """
        Return True if this validator
        supports this file.
        """

        raise NotImplementedError


    @abstractmethod
    def validate(
        self,
        data: Any,
    ) -> list[str]:
        """
        Return list of validation errors.
        Empty list = valid.
        """

        raise NotImplementedError