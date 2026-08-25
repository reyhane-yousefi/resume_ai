from app.ai.llm.llm_service import LLMService
from app.ai.llm.prompt_builder import PromptBuilder
from app.ai.llm.response_parser import ResponseParser


class ResumeLLMAnalyzer:

    @staticmethod
    def analyze(
        *,
        resume_text: str,
        job_role: str,
        rule_engine_result: dict,
    ) -> dict:

        system_prompt, user_prompt = (
            PromptBuilder.build_resume_analysis(
                resume_text=resume_text,
                job_role=job_role,
                rule_engine_result=rule_engine_result,
            )
        )

        response = LLMService.generate(
            system_prompt=system_prompt,
            user_prompt=user_prompt,
        )

        return ResponseParser.parse(
            response,
        )