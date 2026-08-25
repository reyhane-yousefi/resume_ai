from .base_provider import BaseLLMProvider


class MockProvider(BaseLLMProvider):
    """
    Fake LLM provider used during development.

    This allows the whole AI pipeline to work
    without calling OpenAI.
    """

    def generate(
        self,
        *,
        system_prompt: str,
        user_prompt: str,
        model: str,
        temperature: float,
        max_tokens: int,
    ):

        return {
            "response": """
{
    "score": 84,
    "grade": "B",

    "strengths": [
        "Good project experience",
        "Clear education section",
        "Readable layout"
    ],

    "weaknesses": [
        "Missing measurable achievements",
        "Weak ATS keywords"
    ],

    "missing_skills": [
        "Docker",
        "Kubernetes",
        "CI/CD"
    ],

    "recommendations": [
        "Add quantified achievements",
        "Improve ATS keywords",
        "Expand technical skills"
    ],

    "summary": "Overall a good resume with room for ATS optimization."
}
"""
        }