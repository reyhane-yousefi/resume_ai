import re


class ExperienceAnalyzer:
    """
    Analyzes resume experience quality.

    Responsibilities:

    - Detect action-based experience
    - Detect measurable achievements
    - Detect technical seniority signals
    - Estimate experience strength

    No final scoring logic here.
    """


    ACTION_WORDS = [
        "built",
        "developed",
        "designed",
        "implemented",
        "created",
        "optimized",
        "improved",
        "managed",
        "deployed",
        "integrated",
        "architected",
        "led",
        "maintained",
        "automated",
        "migrated",
        "refactored",
    ]


    METRIC_PATTERNS = [
        r"\d+%",
        r"\d+\+",
        r"\d+\s*(users|customers|requests|projects|services|systems|employees)",
        r"\$\s?\d+",
        r"\d+\s*(ms|seconds|minutes|hours)",
    ]


    SENIOR_KEYWORDS = [
        "architecture",
        "system design",
        "scalable",
        "lead",
        "senior",
        "production",
        "microservices",
        "distributed systems",
        "cloud",
        "security",
        "performance optimization",
    ]


    @classmethod
    def analyze(
        cls,
        text: str,
    ) -> dict:

        if not text:
            return cls.empty_result()


        text_lower = text.lower()


        action_matches = [
            word
            for word in cls.ACTION_WORDS
            if re.search(
                rf"\b{word}\b",
                text_lower,
            )
        ]


        metric_matches = []

        for pattern in cls.METRIC_PATTERNS:

            metric_matches.extend(
                re.findall(
                    pattern,
                    text_lower,
                )
            )


        senior_matches = [
            keyword
            for keyword in cls.SENIOR_KEYWORDS
            if keyword in text_lower
        ]


        score = 0


        score += min(
            len(action_matches) * 4,
            30,
        )


        score += min(
            len(metric_matches) * 8,
            30,
        )


        score += min(
            len(senior_matches) * 6,
            25,
        )


        if (
            "experience" in text_lower
            or "work history" in text_lower
            or "employment" in text_lower
        ):
            score += 15


        score = min(
            score,
            100,
        )


        return {

            "score": score,

            "action_verbs": action_matches,

            "action_count": len(
                action_matches
            ),

            "metrics": metric_matches,

            "metric_count": len(
                metric_matches
            ),

            "senior_signals": senior_matches,

            "senior_signal_count": len(
                senior_matches
            ),

            "has_achievements": bool(
                metric_matches
            ),

            "quality": cls.get_quality(
                score
            ),

        }


    @staticmethod
    def get_quality(
        score: int,
    ) -> str:

        if score >= 85:
            return "excellent"

        if score >= 65:
            return "strong"

        if score >= 40:
            return "moderate"

        return "weak"



    @staticmethod
    def empty_result():

        return {

            "score": 0,

            "action_verbs": [],

            "action_count": 0,

            "metrics": [],

            "metric_count": 0,

            "senior_signals": [],

            "senior_signal_count": 0,

            "has_achievements": False,

            "quality": "weak",

        }