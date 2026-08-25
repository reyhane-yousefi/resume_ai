import re


class SkillMatcher:

    @staticmethod
    def match(
        tokens: list[str],
        skills: list[dict],
    ) -> list[dict]:

        results = []

        text = " ".join(tokens).lower()


        for skill in skills:

            names = [
                skill["skill"]
            ]

            names.extend(
                skill.get(
                    "aliases",
                    []
                )
            )


            matched = False


            for name in names:

                name = name.lower().strip()


                if not name:
                    continue


                # Handle short technical skills like C, R, Go separately
                if len(name) <= 2:

                    pattern = (
                        r"(?<![a-zA-Z])"
                        + re.escape(name)
                        + r"(?![a-zA-Z])"
                    )

                else:

                    pattern = (
                        r"\b"
                        + re.escape(name)
                        + r"\b"
                    )


                if re.search(
                    pattern,
                    text,
                ):

                    matched = True
                    break


            if matched:

                results.append(
                    {
                        "skill": skill["skill"],
                        "category": skill["category"],
                        "confidence": 1.0,
                    }
                )


        return results