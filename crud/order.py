from fastapi import HTTPException
from sqlalchemy.orm import Session

import models
import schemas


# ==========================
# Create Order
# ==========================

def create_order(
    db: Session,
    user_id: int,
    order: schemas.OrderCreate,
):

    try:

        db_order = models.Order(
            user_id=user_id,
            status="Pending",
            total_amount=0.0,
        )

        db.add(db_order)
        db.flush()

        total = 0.0

        for item in order.items:

            product = (
                db.query(models.Product)
                .filter(models.Product.id == item.product_id)
                .first()
            )

            if product is None:
                raise HTTPException(
                    status_code=404,
                    detail=f"Product {item.product_id} not found",
                )

            if product.stock < item.quantity:
                raise HTTPException(
                    status_code=400,
                    detail=f"Insufficient stock for {product.name}",
                )

            subtotal = float(product.price) * item.quantity

            order_item = models.OrderItem(
                order_id=db_order.id,
                product_id=product.id,
                quantity=item.quantity,
                price=float(product.price),
            )

            db.add(order_item)

            product.stock = product.stock - item.quantity

            total += subtotal

        db_order.total_amount = total

        db.commit()
        db.refresh(db_order)

        return {
            "message": "Order created successfully",
            "order": db_order,
        }

    except Exception:
        db.rollback()
        raise


# ==========================
# Get All Orders
# ==========================

def get_orders(db: Session):

    return db.query(models.Order).all()


# ==========================
# Get Order By ID
# ==========================

def get_order(
    db: Session,
    order_id: int,
):

    order = (
        db.query(models.Order)
        .filter(models.Order.id == order_id)
        .first()
    )

    if order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    return order


# ==========================
# Update Order Status
# ==========================

def update_order_status(
    db: Session,
    order_id: int,
    order: schemas.OrderUpdate,
):

    db_order = (
        db.query(models.Order)
        .filter(models.Order.id == order_id)
        .first()
    )

    if db_order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    db_order.status = order.status

    db.commit()
    db.refresh(db_order)

    return {
        "message": "Order updated successfully",
        "order": db_order,
    }


# ==========================
# Cancel Order
# ==========================

def cancel_order(
    db: Session,
    order_id: int,
):

    db_order = (
        db.query(models.Order)
        .filter(models.Order.id == order_id)
        .first()
    )

    if db_order is None:
        raise HTTPException(
            status_code=404,
            detail="Order not found",
        )

    if db_order.status == "Cancelled":
        raise HTTPException(
            status_code=400,
            detail="Order already cancelled",
        )

    for item in db_order.order_items:

        product = (
            db.query(models.Product)
            .filter(models.Product.id == item.product_id)
            .first()
        )

        if product is not None:
            product.stock = product.stock + item.quantity

    db_order.status = "Cancelled"

    db.commit()

    return {
        "message": "Order cancelled successfully",
    }


# ==========================
# Order History
# ==========================

def order_history(
    db: Session,
    user_id: int,
):

    return (
        db.query(models.Order)
        .filter(models.Order.user_id == user_id)
        .all()
    )