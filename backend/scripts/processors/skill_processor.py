from __future__ import annotations

from pathlib import Path
from typing import Any

from .base_processor import BaseProcessor


class SkillProcessor(BaseProcessor):
    """
    Processor for skills.json.

    Responsibilities:
    - Add numeric id
    - Generate slug
    - Normalize skill structure
    - Preserve existing data
    """


    TARGET_FILE = "skills.json"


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

        used_slugs = set()


        for index, skill in enumerate(
            data,
            start=1,
        ):

            if not isinstance(
                skill,
                dict,
            ):
                continue


            # add numeric id
            if (
                "id" not in skill
                or isinstance(
                    skill.get("id"),
                    str,
                )
            ):

                old_id = skill.get(
                    "id"
                )


                if (
                    old_id
                    and
                    "slug" not in skill
                ):

                    skill["slug"] = (
                        old_id
                    )


                skill["id"] = index

                changed = True



            # create slug
            if (
                "slug" not in skill
                and "name" in skill
            ):

                skill["slug"] = (
                    self.create_slug(
                        skill["name"]
                    )
                )

                changed = True



            # normalize slug duplicates
            original_slug = skill.get(
                "slug"
            )


            if original_slug:

                slug = original_slug


                counter = 1

                while slug in used_slugs:

                    counter += 1

                    slug = (
                        f"{original_slug}_{counter}"
                    )


                if slug != original_slug:

                    skill["slug"] = slug

                    changed = True


                used_slugs.add(
                    slug
                )



            normalized = self.normalize(
                skill
            )


            if normalized != skill:

                data[index - 1] = normalized

                changed = True


        return changed



    def create_slug(
        self,
        name: str,
    ) -> str:

        return (
            name.lower()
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



    def normalize(
        self,
        skill: dict,
    ) -> dict:

        result = {}


        preferred_order = [

            "id",

            "slug",

            "name",

            "category",

            "subcategory",

            "aliases",

            "description",

            "weight",

        ]


        for key in preferred_order:

            if key in skill:

                result[key] = skill[key]


        for key, value in skill.items():

            if key not in result:

                result[key] = value


        return result