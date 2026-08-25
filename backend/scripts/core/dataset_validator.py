from __future__ import annotations

from pathlib import Path

from scripts.validators import (
    AliasValidator,
    RoleSkillValidator,
    RoleValidator,
    SkillValidator,
)


class DatasetValidator:

    def __init__(self):

        self.validators = [

            RoleValidator(),

            SkillValidator(),

            AliasValidator(),

            RoleSkillValidator(),

        ]

    def validate(

        self,

        file_path: Path,

        data,

    ) -> bool:

        valid = True

        for validator in self.validators:

            if not validator.can_validate(
                file_path
            ):
                continue

            errors = validator.validate(
                data
            )

            if not errors:
                continue

            valid = False

            print()

            print(
                f"[VALIDATION ERROR] {file_path.name}"
            )

            for error in errors:

                print(
                    f" • {error}"
                )

            print()

        return valid