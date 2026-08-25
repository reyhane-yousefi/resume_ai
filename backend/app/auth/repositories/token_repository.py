from datetime import datetime
from sqlalchemy.orm import Session

from app.models.refresh_token import RefreshToken
from app.models.revoked_token import RevokedToken


class TokenRepository:
    """
    Database operations for refresh and revoked tokens.
    """

    @staticmethod
    def create_refresh_token(
        db: Session,
        user_id: int,
        token: str,
        expires_at: datetime,
    ) -> RefreshToken:

        refresh = RefreshToken(
            user_id=user_id,
            token=token,
            expires_at=expires_at,
        )

        db.add(refresh)
        db.commit()
        db.refresh(refresh)

        return refresh

    @staticmethod
    def get_refresh_token(
        db: Session,
        token: str,
    ) -> RefreshToken | None:

        return (
            db.query(RefreshToken)
            .filter(
                RefreshToken.token == token,
            )
            .first()
        )

    @staticmethod
    def revoke_refresh_token(
        db: Session,
        refresh: RefreshToken,
    ):

        refresh.is_revoked = True

        db.commit()

    @staticmethod
    def add_revoked_jti(
        db: Session,
        jti: str,
        expires_at: datetime,
    ):

        revoked = RevokedToken(
            jti=jti,
            expires_at=expires_at,
        )

        db.add(revoked)
        db.commit()

    @staticmethod
    def is_revoked(
        db: Session,
        jti: str,
    ) -> bool:

        return (
            db.query(RevokedToken)
            .filter(
                RevokedToken.jti == jti,
            )
            .first()
            is not None
        )