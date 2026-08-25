from app.ai.semantic.semantic_matcher import SemanticMatcher


def test_semantic_skill_matching():

    resume_text = """
    Frontend Developer experienced in
    building modern web applications.
    """

    candidates = [
        "React",
        "JavaScript",
        "Docker",
    ]

    result = SemanticMatcher.match(
        text=resume_text,
        candidates=candidates,
    )

    print(result)

    assert isinstance(
        result,
        list,
    )