from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_processor import BaseProcessor


class AliasProcessor(BaseProcessor):
    """
    Processor for skill_aliases.json.

    Responsibilities:
    - Add numeric id
    - Normalize alias data
    - Generate slug references
    """


    TARGET_FILE = "skill_aliases.json"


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


        for index, item in enumerate(
            data,
            start=1,
        ):

            if not isinstance(
                item,
                dict,
            ):
                continue


            if "id" not in item:

                item["id"] = index

                changed = True



            if (
                "alias" in item
                and
                isinstance(
                    item["alias"],
                    str,
                )
            ):

                normalized = (
                    item["alias"]
                    .strip()
                )


                if normalized != item["alias"]:

                    item["alias"] = normalized

                    changed = True



            if (
                "slug" not in item
                and
                "alias" in item
            ):

                item["slug"] = (
                    self.create_slug(
                        item["alias"]
                    )
                )

                changed = True



        return changed



    def create_slug(
        self,
        value: str,
    ) -> str:

        return (
            value.lower()
            .strip()
            .replace(
                " ",
                "_",
            )
            .replace(
                "-",
                "_",
            )
            .replace(
                ".",
                "",
            )
        )