from datetime import datetime

from sqlalchemy.orm import Session

from app.models.refresh_token import RefreshToken


class RefreshTokenRepository:

    @staticmethod
    def create(
        db: Session,
        *,
        user_id: int,
        token: str,
        expires_at: datetime,
    ) -> RefreshToken:
        refresh_token = RefreshToken(
            user_id=user_id,
            token=token,
            expires_at=expires_at,
        )

        db.add(refresh_token)
        db.commit()
        db.refresh(refresh_token)

        return refresh_token

    @staticmethod
    def get_by_token(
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
    def revoke(
        db: Session,
        refresh_token: RefreshToken,
    ) -> None:

        refresh_token.is_revoked = True

        db.commit()

    @staticmethod
    def delete_expired(
        db: Session,
    ) -> None:

        db.query(
            RefreshToken,
        ).filter(
            RefreshToken.expires_at < datetime.utcnow(),
        ).delete()

        db.commit()