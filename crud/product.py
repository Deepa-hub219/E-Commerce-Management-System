import os
import shutil
from typing import Optional

from fastapi import HTTPException, UploadFile
from sqlalchemy import asc, desc
from sqlalchemy.orm import Session

import models
import schemas

UPLOAD_DIR = "uploads/products"

os.makedirs(UPLOAD_DIR, exist_ok=True)


# ==========================
# Create Product
# ==========================

def create_product(
    db: Session,
    product: schemas.ProductCreate,
):

    category = db.query(models.Category).filter(
        models.Category.id == product.category_id
    ).first()

    if not category:
        raise HTTPException(
            status_code=404,
            detail="Category not found",
        )

    db_product = models.Product(
        name=product.name,
        description=product.description,
        price=product.price,
        stock=product.stock,
        category_id=product.category_id,
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return {
        "message": "Product created successfully",
        "product": db_product,
    }


# ==========================
# Upload Product Image
# ==========================

def upload_product_image(
    db: Session,
    product_id: int,
    file: UploadFile,
):

    product = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    if file.filename is None:
        raise HTTPException(
            status_code=400,
            detail="Uploaded file must include a filename",
        )

    file_path = os.path.join(
        UPLOAD_DIR,
        file.filename,
    )

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    image = models.ProductImage(
        product_id=product.id,
        image_name=file.filename,
        image_path=file_path,
    )

    db.add(image)
    db.commit()
    db.refresh(image)

    return {
        "message": "Image uploaded successfully",
        "image": image,
    }


# ==========================
# Get All Products
# ==========================

def get_products(
    db: Session,
    skip: int = 0,
    limit: int = 10,
    search: Optional[str] = None,
    category_id: Optional[int] = None,
    min_price: Optional[float] = None,
    max_price: Optional[float] = None,
    sort_by: str = "id",
    order: str = "asc",
):

    query = db.query(models.Product)

    if search:
        query = query.filter(
            models.Product.name.ilike(f"%{search}%")
        )

    if category_id:
        query = query.filter(
            models.Product.category_id == category_id
        )

    if min_price is not None:
        query = query.filter(
            models.Product.price >= min_price
        )

    if max_price is not None:
        query = query.filter(
            models.Product.price <= max_price
        )

    if hasattr(models.Product, sort_by):

        column = getattr(models.Product, sort_by)

        if order.lower() == "desc":
            query = query.order_by(desc(column))
        else:
            query = query.order_by(asc(column))

    return query.offset(skip).limit(limit).all()


# ==========================
# Get Product By ID
# ==========================

def get_product(
    db: Session,
    product_id: int,
):

    product = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    return product


# ==========================
# Update Product
# ==========================

def update_product(
    db: Session,
    product_id: int,
    product: schemas.ProductUpdate,
):

    db_product = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if not db_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    update_data = product.model_dump(exclude_unset=True)

    if "category_id" in update_data and update_data["category_id"] is not None:
        category = db.query(models.Category).filter(
            models.Category.id == update_data["category_id"]
        ).first()
        if not category:
            raise HTTPException(
                status_code=404,
                detail="Category not found",
            )

    for key, value in update_data.items():
        setattr(db_product, key, value)

    db.commit()
    db.refresh(db_product)

    return {
        "message": "Product updated successfully",
        "product": db_product,
    }


# ==========================
# Delete Product
# ==========================

def delete_product(
    db: Session,
    product_id: int,
):

    db_product = db.query(models.Product).filter(
        models.Product.id == product_id
    ).first()

    if not db_product:
        raise HTTPException(
            status_code=404,
            detail="Product not found",
        )

    db.delete(db_product)
    db.commit()

    return {
        "message": "Product deleted successfully",
    }