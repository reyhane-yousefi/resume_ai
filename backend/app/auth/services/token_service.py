import uuid

from datetime import datetime, timedelta, timezone

from jose import jwt
from sqlalchemy.orm import Session

from app.core.config import settings

from app.auth.repositories.token_repository import (
    TokenRepository,
)


class TokenService:
    """
    Production JWT service.

    Features

    - Access Token
    - Refresh Token
    - Rotation
    - Revocation
    """

    @staticmethod
    def create_refresh_token(
        db: Session,
        user_id: int,
    ) -> str:

        expire = (
            datetime.now(timezone.utc)
            + timedelta(days=30)
        )

        payload = {
            "sub": str(user_id),
            "type": "refresh",
            "exp": expire,
            "jti": str(uuid.uuid4()),
        }

        token = jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm=settings.ALGORITHM,
        )

        TokenRepository.create_refresh_token(
            db=db,
            user_id=user_id,
            token=token,
            expires_at=expire,
        )

        return token

    @staticmethod
    def revoke_refresh_token(
        db: Session,
        token: str,
    ):

        refresh = TokenRepository.get_refresh_token(
            db,
            token,
        )

        if refresh:

            TokenRepository.revoke_refresh_token(
                db,
                refresh,
            )