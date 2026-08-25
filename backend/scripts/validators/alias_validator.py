from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_validator import BaseValidator


class AliasValidator(BaseValidator):

    TARGET_FILE = "skill_aliases.json"

    def can_validate(
        self,
        file_path: Path,
    ) -> bool:

        return file_path.name == self.TARGET_FILE

    def validate(
        self,
        data: Any,
    ) -> list[str]:

        errors = []

        if not isinstance(data, list):

            return [
                "skill_aliases.json must contain a list."
            ]

        ids = set()

        for index, item in enumerate(
            data,
            start=1,
        ):

            if not isinstance(item, dict):

                errors.append(
                    f"Item #{index} is invalid."
                )

                continue

            item_id = item.get("id")

            if item_id is None:

                errors.append(
                    f"Item #{index}: missing id."
                )

            elif item_id in ids:

                errors.append(
                    f"Duplicate id: {item_id}"
                )

            else:

                ids.add(item_id)

            if not item.get("skill"):

                errors.append(
                    f"Item #{index}: missing skill."
                )

            aliases = item.get("aliases")

            if aliases is None:

                errors.append(
                    f"Item #{index}: missing aliases."
                )

                continue

            if not isinstance(
                aliases,
                list,
            ):

                errors.append(
                    f"Item #{index}: aliases must be a list."
                )

                continue

            if len(aliases) == 0:

                errors.append(
                    f"Item #{index}: aliases list is empty."
                )

                continue

            for alias in aliases:

                if (
                    not isinstance(alias, str)
                    or not alias.strip()
                ):

                    errors.append(
                        f"Item #{index}: invalid alias."
                    )

        return errors