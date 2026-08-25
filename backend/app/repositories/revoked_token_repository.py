from datetime import datetime

from sqlalchemy.orm import Session

from app.models.revoked_token import RevokedToken


class RevokedTokenRepository:

    @staticmethod
    def add(
        db: Session,
        *,
        jti: str,
        expires_at: datetime,
    ) -> RevokedToken:

        revoked = RevokedToken(
            jti=jti,
            expires_at=expires_at,
        )

        db.add(revoked)

        db.commit()

        db.refresh(revoked)

        return revoked

    @staticmethod
    def exists(
        db: Session,
        jti: str,
    ) -> bool:

        return (
            db.query(
                RevokedToken,
            )
            .filter(
                RevokedToken.jti == jti,
            )
            .first()
            is not None
        )

    @staticmethod
    def delete_expired(
        db: Session,
    ) -> None:

        db.query(
            RevokedToken,
        ).filter(
            RevokedToken.expires_at < datetime.utcnow(),
        ).delete()

        db.commit()