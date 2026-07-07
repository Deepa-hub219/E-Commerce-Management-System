from typing import Optional

from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud.users as user_crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/users",
    tags=["Users"]
)


# ==========================
# Get All Users
# ==========================

@router.get("/", response_model=list[schemas.UserResponse])
def get_all_users(
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = None,
    role: Optional[str] = None,
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db),
):
    return user_crud.get_users(
        db=db,
        skip=skip,
        limit=limit,
        search=search,
        role=role,
        sort_by=sort_by,
        order=order,
    )


# ==========================
# Get User By ID
# ==========================

@router.get("/{user_id}", response_model=schemas.UserResponse)
def get_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    return user_crud.get_user(
        db,
        user_id,
    )


# ==========================
# Update User
# ==========================

@router.put("/{user_id}")
def update_user(
    user_id: int,
    user: schemas.UserUpdate,
    db: Session = Depends(get_db),
):
    return user_crud.update_user(
        db,
        user_id,
        user,
    )


# ==========================
# Soft Delete User
# ==========================

@router.delete("/{user_id}")
def delete_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    return user_crud.delete_user(
        db,
        user_id,
    )


# ==========================
# Restore User
# ==========================

@router.put("/restore/{user_id}")
def restore_user(
    user_id: int,
    db: Session = Depends(get_db),
):
    return user_crud.restore_user(
        db,
        user_id,
    )