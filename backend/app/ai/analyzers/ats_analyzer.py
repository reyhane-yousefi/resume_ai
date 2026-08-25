import re


class ATSAnalyzer:
    """
    ATS compatibility analyzer.

    Responsibilities:
    - Detect ATS problems
    - Check resume readability
    - Check required sections
    - Provide issues

    No final scoring here.
    """


    REQUIRED_SECTIONS = [
        "experience",
        "education",
        "skills",
    ]


    OPTIONAL_SECTIONS = [
        "projects",
        "summary",
        "certificates",
    ]


    @classmethod
    def analyze(
        cls,
        text: str,
    ) -> dict:

        if not text:

            return cls.empty_result()


        text_lower = text.lower()


        issues = []

        checks = {}


        checks["email"] = bool(
            re.search(
                r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
                text,
            )
        )


        checks["phone"] = bool(
            re.search(
                r"(\+?\d[\d\s\-]{7,})",
                text,
            )
        )


        checks["github"] = (
            "github" in text_lower
        )


        checks["linkedin"] = (
            "linkedin" in text_lower
        )


        if not checks["email"]:

            issues.append(
                "Email is missing."
            )


        if not checks["phone"]:

            issues.append(
                "Phone number is missing."
            )


        if not checks["github"]:

            issues.append(
                "GitHub profile is missing."
            )


        if not checks["linkedin"]:

            issues.append(
                "LinkedIn profile is missing."
            )


        sections = {}


        for section in (
            cls.REQUIRED_SECTIONS
            +
            cls.OPTIONAL_SECTIONS
        ):

            exists = (
                section in text_lower
            )

            sections[section] = exists


        for section in cls.REQUIRED_SECTIONS:

            if not sections[section]:

                issues.append(
                    f"{section.title()} section not found."
                )


        word_count = len(
            text.split()
        )


        if word_count < 180:

            issues.append(
                "Resume is too short."
            )


        return {

            "passed": len(issues) == 0,

            "issues": issues,

            "checks": checks,

            "sections": sections,

            "word_count": word_count,

        }


    @staticmethod
    def empty_result():

        return {

            "passed": False,

            "issues": [
                "Resume text is empty."
            ],

            "checks": {},

            "sections": {},

            "word_count": 0,

        }