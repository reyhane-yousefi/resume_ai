from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_processor import BaseProcessor


class RoleProcessor(BaseProcessor):
    """
    Processor for roles.json.

    Responsibilities:
    - Validate role structure
    - Convert old id format to slug
    - Add numeric id
    - Normalize data
    """


    TARGET_FILE = "roles.json"


    def can_process(
        self,
        file_path: Path,
    ) -> bool:

        return (
            file_path.name
            ==
            self.TARGET_FILE
        )


    def process(
        self,
        data: Any,
    ) -> bool:

        if not isinstance(
            data,
            list,
        ):
            return False


        changed = False


        for index, role in enumerate(data, start=1):

            if not isinstance(
                role,
                dict,
            ):
                continue


            # add numeric id
            if "id" not in role or isinstance(
                role.get("id"),
                str,
            ):

                old_id = role.get(
                    "id"
                )


                if old_id and "slug" not in role:

                    role["slug"] = old_id


                role["id"] = index

                changed = True



            # generate slug if missing
            if (
                "slug" not in role
                and "name" in role
            ):

                role["slug"] = (
                    role["name"]
                    .lower()
                    .replace(
                        " ",
                        "_",
                    )
                )

                changed = True



            # normalize fields order
            normalized = self.normalize(
                role
            )


            if normalized != role:

                data[index - 1] = normalized

                changed = True


        return changed



    def normalize(
        self,
        role: dict,
    ) -> dict:

        result = {}


        if "id" in role:

            result["id"] = role["id"]


        if "slug" in role:

            result["slug"] = role["slug"]


        if "name" in role:

            result["name"] = role["name"]


        for key, value in role.items():

            if key not in result:

                result[key] = value


        return result