from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

from app.db.session import get_db
from app.auth.dependencies import get_current_user
from app.repositories.user_repository import UserRepository
from app.auth.services.token_service import TokenService

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)

from app.schemas.user import (
    UserRegister,
    UserLogin,
    UserResponse,
)

from app.auth.schemas.refresh import (
    RefreshRequest,
    RefreshResponse,
)

from app.models.user import User


router = APIRouter(
    prefix="/auth",
    tags=["Auth"],
)


# REGISTER

@router.post(
    "/register",
    response_model=UserResponse,
    status_code=status.HTTP_201_CREATED,
)
def register(
    data: UserRegister,
    db: Session = Depends(get_db),
):

    existing_user = UserRepository.get_by_email(
        db,
        data.email,
    )

    if existing_user:
        raise HTTPException(
            status_code=400,
            detail="Email already registered.",
        )

    user = UserRepository.create(
        db,
        email=data.email,
        hashed_password=hash_password(
            data.password,
        ),
    )

    return user


# LOGIN

@router.post("/login")
def login(
    data: UserLogin,
    db: Session = Depends(get_db),
):

    user = UserRepository.get_by_email(
        db,
        data.email,
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials.",
        )

    if not verify_password(
        data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials.",
        )

    access_token = create_access_token(
        {
            "user_id": user.id,
        }
    )

    refresh_token = TokenService.create_refresh_token(
        db,
        user.id,
    )

    return {
        "access_token": access_token,
        "refresh_token": refresh_token,
        "token_type": "bearer",
    }


# OAUTH2 TOKEN

@router.post("/token")
def token(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):

    user = UserRepository.get_by_email(
        db,
        form_data.username,
    )

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials.",
        )

    if not verify_password(
        form_data.password,
        user.hashed_password,
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid credentials.",
        )

    access_token = create_access_token(
        {
            "user_id": user.id,
        }
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
    }


# REFRESH TOKEN

@router.post(
    "/refresh",
    response_model=RefreshResponse,
)
def refresh_token(
    data: RefreshRequest,
    db: Session = Depends(get_db),
):

    from jose import jwt, JWTError
    from app.core.config import settings

    try:
        payload = jwt.decode(
            data.refresh_token,
            settings.SECRET_KEY,
            algorithms=[settings.ALGORITHM],
        )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token.",
        )

    if payload.get("type") != "refresh":
        raise HTTPException(
            status_code=401,
            detail="Invalid refresh token.",
        )

    user_id = int(
        payload.get("sub")
    )

    access_token = create_access_token(
        {
            "user_id": user_id,
        }
    )

    new_refresh_token = TokenService.create_refresh_token(
        db,
        user_id,
    )
    return {
        "access_token": access_token,
        "refresh_token": new_refresh_token,
        "token_type": "bearer",
    }


# CURRENT USER

@router.get(
    "/me",
    response_model=UserResponse,
)
def me(
    current_user: User = Depends(get_current_user),
):

    return current_user