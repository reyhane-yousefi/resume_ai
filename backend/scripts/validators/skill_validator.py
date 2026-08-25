from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_validator import BaseValidator


class SkillValidator(BaseValidator):

    TARGET_FILE = "skills.json"

    def can_validate(self, file_path: Path) -> bool:
        return file_path.name == self.TARGET_FILE

    def validate(self, data: Any) -> list[str]:

        errors = []

        if not isinstance(data, list):
            return ["skills.json must contain a list."]

        ids = set()
        slugs = set()

        for index, skill in enumerate(data, start=1):

            if not isinstance(skill, dict):
                errors.append(f"Skill #{index} is invalid.")
                continue

            if "id" not in skill:
                errors.append(f"Skill #{index}: missing id.")
            elif skill["id"] in ids:
                errors.append(f"Duplicate skill id: {skill['id']}")
            else:
                ids.add(skill["id"])

            slug = skill.get("slug")

            if not slug:
                errors.append(f"Skill #{index}: missing slug.")
            elif slug in slugs:
                errors.append(f"Duplicate skill slug: {slug}")
            else:
                slugs.add(slug)

            if not skill.get("name"):
                errors.append(f"{slug}: missing name.")

        return errors