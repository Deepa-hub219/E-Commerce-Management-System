from typing import Optional

from fastapi import (
    APIRouter,
    Depends,
    File,
    UploadFile,
)
from sqlalchemy.orm import Session

import crud.product as product_crud
import schemas
from database import get_db

router = APIRouter(
    prefix="/products",
    tags=["Products"],
)


# ==========================
# Create Product
# ==========================

@router.post("/")
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db),
):
    return product_crud.create_product(
        db,
        product,
    )


# ==========================
# Upload Product Image
# ==========================

@router.post("/{product_id}/upload-image")
def upload_product_image(
    product_id: int,
    file: UploadFile = File(...),
    db: Session = Depends(get_db),
):
    return product_crud.upload_product_image(
        db,
        product_id,
        file,
    )


# ==========================
# Get All Products
# ==========================

@router.get("/", response_model=list[schemas.ProductResponse])
def get_products(
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    sort_by: str = "id",
    order: str = "asc",
    db: Session = Depends(get_db),
):
    return product_crud.get_products(
        db=db,
        skip=skip,
        limit=limit,
        search=search,
        category_id=category_id,
        min_price=min_price,
        max_price=max_price,
        sort_by=sort_by,
        order=order,
    )


# ==========================
# Get Product By ID
# ==========================

@router.get("/{product_id}", response_model=schemas.ProductResponse)
def get_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    return product_crud.get_product(
        db,
        product_id,
    )


# ==========================
# Update Product
# ==========================

@router.put("/{product_id}")
def update_product(
    product_id: int,
    product: schemas.ProductUpdate,
    db: Session = Depends(get_db),
):
    return product_crud.update_product(
        db,
        product_id,
        product,
    )


# ==========================
# Delete Product
# ==========================

@router.delete("/{product_id}")
def delete_product(
    product_id: int,
    db: Session = Depends(get_db),
):
    return product_crud.delete_product(
        db,
        product_id,
    )