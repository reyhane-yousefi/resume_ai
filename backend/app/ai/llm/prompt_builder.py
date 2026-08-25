from app.ai.llm.models import LLMTask

from app.ai.llm.prompts import PROMPTS


class PromptBuilder:

    @staticmethod
    def build_resume_analysis(

        *,

        resume_text: str,

        job_role: str,

        rule_engine_result: dict,

    ):

        return (
            PROMPTS[LLMTask.RESUME_ANALYSIS],

            f"""
Job Role

{job_role}


Resume

{resume_text}


Rule Engine Result

{rule_engine_result}
""",
        )

    @staticmethod
    def build_resume_rewrite(

        *,

        resume_text: str,

    ):

        return (

            PROMPTS[LLMTask.RESUME_REWRITE],

            resume_text,

        )

    @staticmethod
    def build_cover_letter(

        *,

        resume_text: str,

        company: str,

        position: str,

    ):

        return (

            PROMPTS[LLMTask.COVER_LETTER],

            f"""
Company

{company}


Position

{position}


Resume

{resume_text}
""",
        )

    @staticmethod
    def build_interview(

        *,

        resume_text: str,

        job_role: str,

    ):

        return (

            PROMPTS[LLMTask.INTERVIEW],

            f"""
Job Role

{job_role}


Resume

{resume_text}
""",
        )

    @staticmethod
    def build_chat(

        *,

        resume_text: str,

        question: str,

    ):

        return (

            PROMPTS[LLMTask.CHAT],

            f"""
Resume

{resume_text}


Question

{question}
""",
        )

    @staticmethod
    def build_skill_gap(

        *,

        resume_text: str,

        job_role: str,

    ):

        return (

            PROMPTS[LLMTask.SKILL_GAP],

            f"""
Job Role

{job_role}


Resume

{resume_text}
""",
        )