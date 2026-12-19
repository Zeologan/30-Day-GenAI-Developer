
from fastapi import APIRouter, Depends, HTTPException

from fastapi.security import OAuth2PasswordRequestForm

from sqlalchemy.orm import Session

from app.database import get_db

from app.models import User

from app.schemas import (
    UserCreate,
    UserResponse,
    TokenResponse
)

from app.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.dependencies import get_current_user


router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# REGISTER USER

@router.post(
    "/register",
    response_model=UserResponse
)
def register_user(

    user_data: UserCreate,

    db: Session = Depends(get_db)

):

    existing_user = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=409,
            detail="Email already registered"
        )

    new_user = User(

        email=user_data.email,

        hashed_password=hash_password(
            user_data.password
        ),

        # Never accept role from public registration.
        role="user"

    )

    db.add(new_user)

    db.commit()

    db.refresh(new_user)

    return new_user


# LOGIN USER

@router.post(
    "/login",
    response_model=TokenResponse
)
def login_user(

    form_data: OAuth2PasswordRequestForm = Depends(),

    db: Session = Depends(get_db)

):

    user = db.query(User).filter(
        User.email == form_data.username
    ).first()

    if not user:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    password_valid = verify_password(
        form_data.password,
        user.hashed_password
    )

    if not password_valid:

        raise HTTPException(
            status_code=401,
            detail="Invalid email or password"
        )

    access_token = create_access_token(
        user_id=user.id,
        role=user.role
    )

    return {

        "access_token": access_token,

        "token_type": "bearer"

    }


# CURRENT USER

@router.get(
    "/me",
    response_model=UserResponse
)
def get_my_profile(

    current_user: User = Depends(
        get_current_user
    )

):

    return current_user
