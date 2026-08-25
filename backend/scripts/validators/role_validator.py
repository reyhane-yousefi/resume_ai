from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_validator import BaseValidator


class RoleValidator(BaseValidator):

    TARGET_FILE = "roles.json"


    def can_validate(
        self,
        file_path: Path,
    ) -> bool:

        return (
            file_path.name
            ==
            self.TARGET_FILE
        )


    def validate(
        self,
        data: Any,
    ) -> list[str]:

        errors: list[str] = []

        if not isinstance(data, list):

            return [
                "roles.json must contain a list."
            ]


        ids = set()
        slugs = set()


        for index, role in enumerate(
            data,
            start=1,
        ):

            if not isinstance(role, dict):

                errors.append(
                    f"Item {index} is not an object."
                )

                continue


            role_id = role.get("id")
            slug = role.get("slug")
            name = role.get("name")


            if role_id is None:

                errors.append(
                    f"Role #{index}: missing id."
                )

            elif role_id in ids:

                errors.append(
                    f"Duplicate id: {role_id}"
                )

            else:

                ids.add(role_id)


            if not slug:

                errors.append(
                    f"Role #{index}: missing slug."
                )

            elif slug in slugs:

                errors.append(
                    f"Duplicate slug: {slug}"
                )

            else:

                slugs.add(slug)


            if not name:

                errors.append(
                    f"Role {slug}: missing name."
                )


        return errors