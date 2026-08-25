from app.ai.job.experience_parser import ExperienceParser
from app.ai.job.language_parser import LanguageParser
from app.ai.job.level_parser import LevelParser
from app.ai.job.worktype_parser import WorkTypeParser


def test_experience_parser():

    text = """
    Senior Backend Developer
    Requires 5 years experience.
    """

    result = ExperienceParser.parse(text)

    assert result["years"] == 5


def test_level_parser():

    text = """
    We are looking for a Senior Backend Developer.
    """

    result = LevelParser.parse(text)

    assert result["level"] == "senior"



def test_language_parser():

    text = """
    English B2 required.
    """

    result = LanguageParser.parse(text)

    assert result["language"] == "English"

    assert result["level"] == "B2"



def test_worktype_parser():

    text = """
    Remote Backend Developer position.
    """

    result = WorkTypeParser.parse(text)

    assert result["remote"] is True