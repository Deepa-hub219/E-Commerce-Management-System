from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

import models
from database import Base, engine
from exceptions import register_exception_handlers

from routers import (
    auth,
    users,
    category,
    product,
    order,
)

# ==========================
# Create Tables
# ==========================

Base.metadata.create_all(bind=engine)

# ==========================
# FastAPI App
# ==========================

app = FastAPI(
    title="E-Commerce API",
    version="1.0.0",
    description="Advanced FastAPI & SQL Project",
)

# ==========================
# Exception Handlers
# ==========================

register_exception_handlers(app)

# ==========================
# Static Files
# ==========================

app.mount(
    "/uploads",
    StaticFiles(directory="uploads"),
    name="uploads",
)

# ==========================
# Routers
# ==========================

app.include_router(auth.router)
app.include_router(users.router)
app.include_router(category.router)
app.include_router(product.router)
app.include_router(order.router)

# ==========================
# Home
# ==========================

@app.get("/")
def home():
    return {
        "message": "Welcome to E-Commerce API",
        "mentor": "Surya",
        "version": "1.0.0"
    }