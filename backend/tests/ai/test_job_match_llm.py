from app.models.resume import Resume
from app.services.job_matching_service import JobMatchingService


def test_job_match_report_llm(
    db_session,
    monkeypatch,
):
    resume = Resume(
        user_id=1,
        title="Test Resume",
        summary="Backend Developer",
    )

    db_session.add(resume)
    db_session.commit()
    db_session.refresh(resume)

    resume_text = """
    Backend Developer

    Skills:
    Python
    FastAPI
    PostgreSQL
    Docker

    Experience:
    Built backend services.
    """

    class FakeJobURLService:

        @staticmethod
        def fetch_job_description(url):
            return {
                "title": "Backend Developer",
                "company": "Test Company",
                "description": """
                Backend Developer

                Required Skills:
                Python
                FastAPI
                PostgreSQL
                Docker
                Kubernetes
                """,
            }

    class FakeResumeContentService:

        @staticmethod
        def get_text(db, resume_id):
            return resume_text

    def fake_llm_analysis(
        *,
        resume_text,
        job_role,
        rule_engine_result,
    ):
        return {
            "score": 84,
            "grade": "B",
            "strengths": [
                "Good backend experience",
            ],
            "weaknesses": [
                "Kubernetes is missing",
            ],
            "missing_skills": [
                "Kubernetes",
            ],
            "recommendations": [
                "Add Kubernetes experience if applicable.",
            ],
            "summary": (
                "Good match with room for improvement."
            ),
        }

    monkeypatch.setattr(
        "app.services.job_matching_service.JobURLService",
        FakeJobURLService,
    )

    monkeypatch.setattr(
        "app.services.job_matching_service.ResumeContentService",
        FakeResumeContentService,
    )

    monkeypatch.setattr(
        "app.services.job_matching_service.ResumeLLMAnalyzer.analyze",
        fake_llm_analysis,
    )

    result = JobMatchingService.match_resume(
        db=db_session,
        resume_id=resume.id,
        user_id=1,
        job_url="https://example.com/test-job",
    )

    assert result is not None

    assert result.overall_score is not None
    assert result.skill_score is not None
    assert result.keyword_score is not None
    assert result.semantic_score is not None

    assert result.result_json is not None

    assert "job" in result.result_json
    assert "job_analysis" in result.result_json
    assert "matching" in result.result_json
    assert "llm" in result.result_json

    llm = result.result_json["llm"]

    assert llm["score"] == 84
    assert llm["grade"] == "B"
    assert "recommendations" in llm
    assert "summary" in llm