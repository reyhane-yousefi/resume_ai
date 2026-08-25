import re


class ExperienceParser:
    """
    Extracts required years of experience
    from job description.
    """

    PATTERNS = [

        r"(\d+)\+?\s*years?\s+of\s+experience",

        r"(\d+)\+?\s*years?\s+experience",

        r"(\d+)\+?\s*years?",

        r"(\d+)\+?\s*yrs?",

        r"minimum\s*(\d+)",

        r"at least\s*(\d+)",

    ]


    @classmethod
    def parse(
        cls,
        text: str,
    ) -> dict:

        if not text:

            return {
                "years": 0,
                "confidence": 0.0,
            }


        text = text.lower()


        for pattern in cls.PATTERNS:

            match = re.search(
                pattern,
                text,
            )

            if match:

                return {

                    "years": int(
                        match.group(1)
                    ),

                    "confidence": 0.9,

                }


        return {

            "years": 0,

            "confidence": 0.2,

        }