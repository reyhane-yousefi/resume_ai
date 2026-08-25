import re


class EvidenceExtractor:
    """
    Extracts skill evidence from resume text.
    """

    @staticmethod
    def extract(
        text: str,
        skill: str,
    ) -> str:

        if not text or not skill:
            return ""

        text_lower = text.lower()
        skill_lower = skill.lower()

        sentences = re.split(
            r"[.!?\n]",
            text,
        )

        for sentence in sentences:

            if skill_lower in sentence.lower():

                return sentence.strip()

        return (
            f"Detected mention of {skill}"
        )