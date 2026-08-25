from app.ai.analyzers.resume_analyzer_service import ResumeAnalyzerService


def test_resume_analysis_pipeline(db_session):

    resume_text = """
    Backend Developer

    Skills:
    Python
    FastAPI
    PostgreSQL

    Experience:
    Built backend services.
    Improved API performance by 30%.

    Projects:
    Resume AI Platform
    """

    result = ResumeAnalyzerService.analyze(
        db=db_session,
        resume_text=resume_text,
        job_role="Backend Developer",
    )

    assert "summary" in result
    assert "analysis" in result
    assert "metadata" in result

    assert result["summary"] is not None
    assert result["analysis"] is not None