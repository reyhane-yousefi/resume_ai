class LevelParser:
    """
    Detects job seniority level from job description.
    """

    LEVELS = {

        "intern": [
            "intern",
            "internship",
            "trainee",
        ],

        "junior": [
            "junior",
            "jr",
            "entry level",
            "entry-level",
            "associate",
        ],

        "mid": [
            "mid",
            "mid-level",
            "middle",
            "intermediate",
        ],

        "senior": [
            "senior",
            "sr",
            "lead",
            "principal",
            "staff",
            "expert",
        ],
    }


    @classmethod
    def parse(
        cls,
        text: str,
    ) -> dict:

        if not text:

            return {
                "level": "unknown",
                "confidence": 0.0,
            }


        text = text.lower()


        scores = {}


        for level, keywords in cls.LEVELS.items():

            score = 0


            for keyword in keywords:

                if keyword in text:

                    score += 1


            if score:

                scores[level] = score



        if not scores:

            return {
                "level": "mid",
                "confidence": 0.3,
            }



        best_level = max(
            scores,
            key=scores.get,
        )


        total = sum(
            scores.values()
        )


        confidence = round(
            scores[best_level]
            /
            total,
            2,
        )


        return {

            "level": best_level,

            "confidence": confidence,

        }