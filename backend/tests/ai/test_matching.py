from app.ai.matching.matching_engine import MatchingEngine


def test_matching_engine():

    resume_text = """
    Backend Developer
    Python FastAPI PostgreSQL
    Docker
    """

    job_data = {
        "required_skills": [
            {
                "name": "Python",
                "importance": 9,
            },
            {
                "name": "FastAPI",
                "importance": 8,
            },
            {
                "name": "Docker",
                "importance": 7,
            },
            {
                "name": "Kubernetes",
                "importance": 6,
            },
        ],
        "keywords": [
            "python",
            "fastapi",
            "postgresql",
            "docker",
            "kubernetes",
        ],
        "text": """
        Backend Developer with Python,
        FastAPI, PostgreSQL, Docker and Kubernetes.
        """,
    }

    result = MatchingEngine.match(
        resume_text=resume_text,
        job_data=job_data,
    )

    assert "overall_score" in result
    assert "skill_score" in result
    assert "keyword_score" in result
    assert "semantic_score" in result

    assert "matched_skills" in result
    assert "missing_skills" in result
    assert "extra_skills" in result

    assert isinstance(
        result["matched_skills"],
        list,
    )

    assert isinstance(
        result["missing_skills"],
        list,
    )

    matched_names = {
        item["name"]
        for item in result["matched_skills"]
    }

    missing_names = {
        item["name"]
        for item in result["missing_skills"]
    }

    assert "Python" in matched_names
    assert "FastAPI" in matched_names
    assert "Docker" in matched_names

    assert "Kubernetes" in missing_names

    assert (
        result["skill_score"] == 75
    )

    assert 0 <= result["overall_score"] <= 100