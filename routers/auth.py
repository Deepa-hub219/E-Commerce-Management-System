from fastapi import APIRouter, Depends
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session

import crud.auth as auth_crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ===========================
# Register
# ===========================

@router.post("/register")
def register(
    user: schemas.UserCreate,
    db: Session = Depends(get_db),
):
    return auth_crud.register(db, user)


# ===========================
# Login
# ===========================

@router.post("/login", response_model=schemas.Token)
def login(
    form_data: OAuth2PasswordRequestForm = Depends(),
    db: Session = Depends(get_db),
):
    login_data = schemas.Login(
        email=form_data.username,
        password=form_data.password,
    )
    return auth_crud.login(db, login_data)


# ===========================
# Refresh Token
# ===========================

@router.post("/refresh")
def refresh_token(
    token: schemas.RefreshTokenRequest,
    db: Session = Depends(get_db),
):
    return auth_crud.refresh_access_token(
        db,
        token.refresh_token,
    )