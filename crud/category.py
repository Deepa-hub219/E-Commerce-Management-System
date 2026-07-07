from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas


# ==========================
# Create Category
# ==========================

def create_category(
    db: Session,
    category: schemas.CategoryCreate,
):

    existing = db.query(models.Category).filter(
        models.Category.name == category.name
    ).first()

    if existing:
        raise HTTPException(
            status_code=400,
            detail="Category already exists"
        )

    new_category = models.Category(
        name=category.name,
        description=category.description,
    )

    db.add(new_category)
    db.commit()
    db.refresh(new_category)

    return {
        "message": "Category created successfully",
        "category": new_category,
    }


# ==========================
# Get All Categories
# ==========================

def get_categories(db: Session):

    return db.query(models.Category).all()


# ==========================
# Get Category By ID
# ==========================

def get_category(
    db: Session,
    category_id: int,
):

    category = db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    return category


# ==========================
# Update Category
# ==========================

def update_category(
    db: Session,
    category_id: int,
    category: schemas.CategoryUpdate,
):

    db_category = db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()

    if not db_category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    if category.name is not None:
        db_category.name = category.name

    if category.description is not None:
        db_category.description = category.description

    db.commit()
    db.refresh(db_category)

    return {
        "message": "Category updated successfully",
        "category": db_category,
    }


# ==========================
# Delete Category
# ==========================

def delete_category(
    db: Session,
    category_id: int,
):

    db_category = db.query(models.Category).filter(
        models.Category.id == category_id
    ).first()

    if not db_category:
        raise HTTPException(
            status_code=404,
            detail="Category not found"
        )

    db.delete(db_category)
    db.commit()

    return {
        "message": "Category deleted successfully"
    }