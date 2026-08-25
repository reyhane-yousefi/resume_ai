from dataclasses import dataclass


@dataclass
class ResumeAIResult:

    score: int
    grade: str
    rule_engine: dict
    llm_analysis: dict
    summary: str
    recommendations: list[dict]