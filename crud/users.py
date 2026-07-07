from typing import Optional

from fastapi import HTTPException
from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

import models
import schemas


# ==========================
# Get All Users
# ==========================

def get_users(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = None,
    role: Optional[str] = None,
    sort_by: str = "id",
    order: str = "asc",
):

    query = db.query(models.User).filter(
        models.User.is_deleted == False
    )

    if search:
        query = query.filter(
            models.User.name.ilike(f"%{search}%")
        )

    if role:
        query = query.filter(
            models.User.role == role
        )

    if hasattr(models.User, sort_by):

        column = getattr(models.User, sort_by)

        if order.lower() == "desc":
            query = query.order_by(desc(column))
        else:
            query = query.order_by(asc(column))

    return query.offset(skip).limit(limit).all()


# ==========================
# Get User By ID
# ==========================

def get_user(
    db: Session,
    user_id: int,
):

    user = db.query(models.User).filter(
        models.User.id == user_id,
        models.User.is_deleted == False
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return user


# ==========================
# Update User
# ==========================

def update_user(
    db: Session,
    user_id: int,
    user: schemas.UserUpdate,
):

    db_user = db.query(models.User).filter(
        models.User.id == user_id,
        models.User.is_deleted == False
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if user.name is not None:
        db_user.name = user.name

    if user.email is not None:
        db_user.email = user.email

    db.commit()
    db.refresh(db_user)

    return {
        "message": "User updated successfully",
        "user": db_user,
    }


# ==========================
# Soft Delete User
# ==========================

def delete_user(
    db: Session,
    user_id: int,
):

    db_user = db.query(models.User).filter(
        models.User.id == user_id,
        models.User.is_deleted == False
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db_user.is_deleted = True

    db.commit()

    return {
        "message": "User deleted successfully"
    }


# ==========================
# Restore User
# ==========================

def restore_user(
    db: Session,
    user_id: int,
):

    db_user = db.query(models.User).filter(
        models.User.id == user_id
    ).first()

    if not db_user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    db_user.is_deleted = False

    db.commit()

    return {
        "message": "User restored successfully"
    }