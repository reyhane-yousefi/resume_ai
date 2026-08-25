from app.ai.skills.extractor import SkillExtractor


def test_skill_extraction(db_session):

    text = """
    Backend developer with Python,
    FastAPI, PostgreSQL, Docker
    and Kubernetes experience.
    """

    result = SkillExtractor.extract(
        db=db_session,
        text=text,
    )

    print(result)

    assert isinstance(
        result,
        list,
    )