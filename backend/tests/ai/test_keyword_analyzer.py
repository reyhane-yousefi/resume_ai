from app.ai.analyzers.keyword_analyzer import KeywordAnalyzer


def test_keyword_analyzer(db_session):

    text = """
    Backend developer.
    Python FastAPI PostgreSQL.
    C.com website example.
    """

    result = KeywordAnalyzer.analyze(
        db=db_session,
        text=text,
    )

    assert "C.com" not in [
        item[0]
        for item in result["top_keywords"]
    ]