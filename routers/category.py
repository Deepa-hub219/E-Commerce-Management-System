from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud.category as category_crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/category",
    tags=["Category"]
)


# ==========================
# Create Category
# ==========================

@router.post("/")
def create_category(
    category: schemas.CategoryCreate,
    db: Session = Depends(get_db),
):
    return category_crud.create_category(
        db,
        category,
    )


# ==========================
# Get All Categories
# ==========================

@router.get("/", response_model=list[schemas.CategoryResponse])
def get_categories(
    db: Session = Depends(get_db),
):
    return category_crud.get_categories(db)


# ==========================
# Get Category By ID
# ==========================

@router.get("/{category_id}", response_model=schemas.CategoryResponse)
def get_category(
    category_id: int,
    db: Session = Depends(get_db),
):
    return category_crud.get_category(
        db,
        category_id,
    )


# ==========================
# Update Category
# ==========================

@router.put("/{category_id}")
def update_category(
    category_id: int,
    category: schemas.CategoryUpdate,
    db: Session = Depends(get_db),
):
    return category_crud.update_category(
        db,
        category_id,
        category,
    )


# ==========================
# Delete Category
# ==========================

@router.delete("/{category_id}")
def delete_category(
    category_id: int,
    db: Session = Depends(get_db),
):
    return category_crud.delete_category(
        db,
        category_id,
    )