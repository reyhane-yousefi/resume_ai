class WorkTypeParser:
    """
    Detects job work type.

    Supports:
    - Remote
    - Hybrid
    - Onsite
    """

    KEYWORDS = {
        "remote": [
            "remote",
            "work from home",
            "wfh",
        ],

        "hybrid": [
            "hybrid",
        ],

        "onsite": [
            "on-site",
            "onsite",
            "office",
            "on site",
        ],
    }


    @classmethod
    def parse(
        cls,
        text: str,
    ) -> dict:

        if not text:
            return {
                "remote": False,
                "hybrid": False,
                "onsite": False,
            }


        text_lower = text.lower()


        return {
            "remote": cls._contains(
                text_lower,
                cls.KEYWORDS["remote"],
            ),

            "hybrid": cls._contains(
                text_lower,
                cls.KEYWORDS["hybrid"],
            ),

            "onsite": cls._contains(
                text_lower,
                cls.KEYWORDS["onsite"],
            ),
        }


    @staticmethod
    def _contains(
        text: str,
        keywords: list[str],
    ) -> bool:

        return any(
            keyword in text
            for keyword in keywords
        )