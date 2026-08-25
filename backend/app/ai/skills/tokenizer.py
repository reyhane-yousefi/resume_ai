import re


class TextTokenizer:

    STOP_WORDS = {
        "and",
        "with",
        "the",
        "a",
        "an",
        "in",
        "on",
        "for",
        "to",
        "of",
        "worked",
        "used",
        "using",
        "experience",
        "experienced",
        "developer",
    }

    @staticmethod
    def tokenize(text: str) -> list[str]:

        if not text:
            return []

        text = text.lower()

        # Extract words and technical terms
        tokens = re.findall(
            r"[a-zA-Z0-9+#]+",
            text,
        )

        # Remove stop words and short tokens
        tokens = [
            token
            for token in tokens
            if token not in TextTokenizer.STOP_WORDS
            and len(token) > 1
        ]

        return tokens