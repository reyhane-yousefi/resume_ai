from sqlalchemy.orm import Session

from app.ai.pipeline.context import ResumeAIContext
from app.ai.pipeline.result import ResumeAIResult
from app.ai.pipeline.result_merger import ResultMerger

from app.ai.analyzers.resume_analyzer_service import (
    ResumeAnalyzerService,
)

from app.ai.llm.resume_llm_analyzer import (
    ResumeLLMAnalyzer,
)


class Pipeline:

    @classmethod
    def run(
        cls,
        *,
        db: Session,
        context: ResumeAIContext,
    ) -> ResumeAIResult:

        rule_result = ResumeAnalyzerService.analyze(
            db=db,
            resume_text=context.resume_text,
            job_role=context.job_role,
        )

        llm_result = ResumeLLMAnalyzer.analyze(
            resume_text=context.resume_text,
            job_role=context.job_role,
            rule_engine_result=rule_result,
        )

        final_result = ResultMerger.merge(
            rule_engine_result=rule_result,
            llm_result=llm_result,
        )

        return ResumeAIResult(
            score=final_result.get(
                "score",
                0,
            ),

            grade=final_result.get(
                "grade",
                "D",
            ),

            rule_engine=final_result.get(
                "rule_engine",
                {},
            ),

            llm_analysis=final_result.get(
                "llm_analysis",
                {},
            ),

            summary=final_result.get(
                "summary",
                "",
            ),

            recommendations=final_result.get(
                "recommendations",
                [],
            ),
        )