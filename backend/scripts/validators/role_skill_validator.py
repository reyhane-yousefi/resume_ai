from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_validator import BaseValidator


class RoleSkillValidator(BaseValidator):

    TARGET_FILE = "role_skills.json"

    def can_validate(self, file_path: Path) -> bool:
        return file_path.name == self.TARGET_FILE

    def validate(self, data: Any) -> list[str]:

        errors = []

        if not isinstance(data, list):
            return ["role_skills.json must contain a list."]

        pairs = set()

        for index, item in enumerate(data, start=1):

            if not isinstance(item, dict):
                errors.append(f"Item #{index} invalid.")
                continue

            role = item.get("role")
            skill = item.get("skill")

            if not role:
                errors.append(
                    f"Row {index}: missing role."
                )

            if not skill:
                errors.append(
                    f"Row {index}: missing skill."
                )

            pair = (role, skill)

            if pair in pairs:
                errors.append(
                    f"Duplicate mapping {role} -> {skill}"
                )

            pairs.add(pair)

        return errors