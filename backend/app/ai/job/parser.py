from sqlalchemy.orm import Session

from app.ai.job.role_parser import RoleParser
from app.ai.job.level_parser import LevelParser
from app.ai.job.experience_parser import ExperienceParser
from app.ai.job.language_parser import LanguageParser
from app.ai.job.worktype_parser import WorkTypeParser

from app.ai.skills.extractor import SkillExtractor


class JobDescriptionParser:
    """
    Main job description analysis pipeline.

    Converts raw job descriptions into
    structured AI-readable data.

    Responsibilities:

    - Role detection
    - Seniority detection
    - Experience extraction
    - Language extraction
    - Work type detection
    - Required skill extraction
    """

    @staticmethod
    def parse(
        db: Session,
        text: str,
    ) -> dict:

        return {

            "source": "job_description",

            "role": RoleParser.parse(
                db=db,
                text=text,
            ),

            "level": LevelParser.parse(
                text,
            ),

            "experience": ExperienceParser.parse(
                text,
            ),

            "languages": LanguageParser.parse(
                text,
            ),

            "work_type": WorkTypeParser.parse(
                text,
            ),

            "required_skills": SkillExtractor.extract(
                db=db,
                text=text,
            ),
        }