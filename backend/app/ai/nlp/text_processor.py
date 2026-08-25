import re


class TextProcessor:
    """
    Basic text preprocessing.

    Responsibilities:

    - Normalize text
    - Remove unwanted characters
    - Tokenize text
    """


    @staticmethod
    def clean(
        text: str,
    ) -> str:

        if not text:
            return ""


        text = text.lower()


        text = re.sub(
            r"\s+",
            " ",
            text,
        )


        text = re.sub(
            r"[^\w\s\+\#\.]",
            "",
            text,
            flags=re.UNICODE,
        )


        return text.strip()


    @staticmethod
    def tokenize(
        text: str,
    ) -> list[str]:

        cleaned = TextProcessor.clean(
            text
        )

        if not cleaned:
            return []

        return cleaned.split()