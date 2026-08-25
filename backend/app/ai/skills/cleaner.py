import re


class TextCleaner:
    """
    Cleans extracted resume text before AI processing.
    """


    @staticmethod
    def clean(text: str) -> str:

        if not text:
            return ""


        text = text.lower()


        # Remove email addresses
        text = re.sub(
            r"\b[\w\.-]+@[\w\.-]+\.\w+\b",
            " ",
            text,
        )


        # Remove URLs
        text = re.sub(
            r"(https?://\S+|www\.\S+)",
            " ",
            text,
        )


        # Remove phone numbers
        text = re.sub(
            r"\+?\d[\d\s\-\(\)]{7,}\d",
            " ",
            text,
        )


        # Remove years
        text = re.sub(
            r"\b(19|20)\d{2}\b",
            " ",
            text,
        )


        # Keep technical characters
        # Example:
        # C++
        # C#
        # .NET
        # Node.js
        text = re.sub(
            r"[^a-zA-Z0-9+#./\- ]",
            " ",
            text,
        )


        # Normalize dots from domains
        text = re.sub(
            r"\.",
            " ",
            text,
        )


        # Normalize spaces
        text = re.sub(
            r"\s+",
            " ",
            text,
        )


        return text.strip()