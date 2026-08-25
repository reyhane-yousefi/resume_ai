import re


class SkillContextAnalyzer:

    STRONG_INDICATORS = {
        "built",
        "developed",
        "created",
        "implemented",
        "designed",
        "used",
        "worked",
        "experience",
        "experienced",
        "developing",
    }

    @staticmethod
    def analyze(
        text: str,
        skill: str,
        base_confidence: float,
    ) -> dict:

        if not text:
            return {
                "skill": skill,
                "confidence": base_confidence,
                "evidence": "",
            }

        sentences = re.split(
            r"[.!?\n]",
            text.lower(),
        )

        evidence = ""

        for sentence in sentences:
            if skill.lower() in sentence:
                evidence = sentence.strip()
                break


        confidence = base_confidence


        for word in SkillContextAnalyzer.STRONG_INDICATORS:
            if word in evidence:
                confidence += 0.05


        if confidence > 1:
            confidence = 1


        return {
            "skill": skill,
            "confidence": round(confidence, 2),
            "evidence": evidence,
        }