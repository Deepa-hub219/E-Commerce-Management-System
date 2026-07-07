from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

import crud.order as order_crud
import schemas
from dependencies import get_current_user
from database import get_db
import models

router = APIRouter(
    prefix="/orders",
    tags=["Orders"]
)


# ==========================
# Create Order
# ==========================

@router.post("/")
def create_order(
    order: schemas.OrderCreate,
    db: Session = Depends(get_db),
    current_user: models.User = Depends(get_current_user),
):
    return order_crud.create_order(
        db=db,
        user_id=current_user.id,
        order=order,
    )


# ==========================
# Get All Orders
# ==========================

@router.get("/", response_model=list[schemas.OrderResponse])
def get_orders(
    db: Session = Depends(get_db),
):
    return order_crud.get_orders(db)


# ==========================
# Get Order By ID
# ==========================

@router.get("/{order_id}", response_model=schemas.OrderResponse)
def get_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    return order_crud.get_order(
        db,
        order_id,
    )


# ==========================
# Update Order Status
# ==========================

@router.put("/{order_id}")
def update_order(
    order_id: int,
    order: schemas.OrderUpdate,
    db: Session = Depends(get_db),
):
    return order_crud.update_order_status(
        db,
        order_id,
        order,
    )


# ==========================
# Cancel Order
# ==========================

@router.put("/cancel/{order_id}")
def cancel_order(
    order_id: int,
    db: Session = Depends(get_db),
):
    return order_crud.cancel_order(
        db,
        order_id,
    )


# ==========================
# Order History
# ==========================

@router.get("/history/{user_id}", response_model=list[schemas.OrderResponse])
def order_history(
    user_id: int,
    db: Session = Depends(get_db),
):
    return order_crud.order_history(
        db,
        user_id,
    )