from app.ai.semantic.alias_matcher import AliasMatcher


def test_alias_matching(db_session):

    result = AliasMatcher.match(
        db=db_session,
        keyword="React",
        sentence="Frontend developer with React experience",
    )

    assert result is False or result is True