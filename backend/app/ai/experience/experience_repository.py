from pathlib import Path
import json


class ExperienceRepository:

    DATA_DIR = (
        Path(__file__)
        .resolve()
        .parents[2]
        / "data"
        / "v1"
        / "experience"
    )


    @classmethod
    def get_patterns(
        cls,
    ) -> list[dict]:

        patterns = []

        if not cls.DATA_DIR.exists():
            return patterns

        for file in cls.DATA_DIR.glob("*.json"):

            with open(
                file,
                encoding="utf-8",
            ) as f:

                data = json.load(f)

                patterns.extend(
                    data
                )

        return patterns