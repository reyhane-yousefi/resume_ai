import re


class LanguageParser:
    """
    Detects language requirements from job descriptions.

    Supports:
    - English requirement detection
    - CEFR levels (A1-C2)
    - Common proficiency keywords
    """

    LEVELS = {
        "a1": "A1",
        "a2": "A2",
        "b1": "B1",
        "b2": "B2",
        "c1": "C1",
        "c2": "C2",
    }

    PROFICIENCY_KEYWORDS = {
        "basic": "Basic",
        "beginner": "Basic",
        "elementary": "Basic",

        "intermediate": "Intermediate",
        "upper intermediate": "Upper Intermediate",

        "advanced": "Advanced",
        "fluent": "Fluent",
        "fluently": "Fluent",
        "native": "Native",
        "native speaker": "Native",
    }

    @classmethod
    def parse(
        cls,
        text: str,
    ) -> dict | None:

        if not text:
            return None

        text_lower = text.lower()

        if not re.search(
            r"\benglish\b",
            text_lower,
        ):
            return None


        result = {
            "language": "English",
            "level": "Required",
            "source": None,
        }


        for level, value in cls.LEVELS.items():

            if re.search(
                rf"\b{level}\b",
                text_lower,
            ):

                result["level"] = value
                result["source"] = "cefr"
                return result


        for keyword, value in cls.PROFICIENCY_KEYWORDS.items():

            if keyword in text_lower:

                result["level"] = value
                result["source"] = "keyword"
                return result


        result["source"] = "requirement"

        return result