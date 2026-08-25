from __future__ import annotations

from pathlib import Path

from .base_processor import BaseProcessor


class RoleSkillProcessor(BaseProcessor):

    FILE_NAME = "role_skills.json"

    def can_process(
        self,
        file_path: Path,
    ) -> bool:

        return (
            file_path.name
            == self.FILE_NAME
        )

    def process(
        self,
        data,
    ) -> bool:

        changed = False

        if not isinstance(
            data,
            list,
        ):
            return False

        for item in data:

            if not isinstance(
                item,
                dict,
            ):
                continue

            if (
                "weight" in item
                and "importance" not in item
            ):

                item["importance"] = item.pop(
                    "weight"
                )

                changed = True

        return changed