from datetime import datetime
from typing import List, Optional

from pydantic import BaseModel, ConfigDict


# =========================
# User Schemas
# =========================

class UserBase(BaseModel):
    name: str
    email: str


class UserCreate(UserBase):
    password: str
    role: str = "user"


class UserUpdate(BaseModel):
    name: Optional[str] = None
    email: Optional[str] = None
    password: Optional[str] = None
    role: Optional[str] = None


class UserResponse(UserBase):
    id: int
    role: str
    is_deleted: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# =========================
# JWT Schemas
# =========================

class Login(BaseModel):
    email: str
    password: str


class Token(BaseModel):
    access_token: str
    refresh_token: str
    token_type: str = "bearer"


# =========================
# Category Schemas
# =========================

class CategoryBase(BaseModel):
    name: str
    description: Optional[str] = None


class CategoryCreate(CategoryBase):
    pass


class CategoryUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None


class CategoryResponse(CategoryBase):
    id: int

    model_config = ConfigDict(from_attributes=True)


# =========================
# Product Image Schemas
# =========================

class ProductImageResponse(BaseModel):
    id: int
    image_name: Optional[str]
    image_path: Optional[str]

    model_config = ConfigDict(from_attributes=True)


# =========================
# Product Schemas
# =========================

class ProductBase(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    stock: int
    category_id: int


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = None
    stock: Optional[int] = None
    category_id: Optional[int] = None


class ProductResponse(ProductBase):
    id: int
    images: List[ProductImageResponse] = []

    model_config = ConfigDict(from_attributes=True)


# =========================
# Order Item Schemas
# =========================

class OrderItemCreate(BaseModel):
    product_id: int
    quantity: int


class OrderItemResponse(BaseModel):
    id: int
    product_id: int
    quantity: int
    price: float

    model_config = ConfigDict(from_attributes=True)


# =========================
# Order Schemas
# =========================

class OrderCreate(BaseModel):
    items: List[OrderItemCreate]


class OrderUpdate(BaseModel):
    status: str


class OrderResponse(BaseModel):
    id: int
    user_id: int
    status: str
    total_amount: float
    created_at: datetime
    order_items: List[OrderItemResponse]

    model_config = ConfigDict(from_attributes=True)


# =========================
# Refresh Token Schema
# =========================

class RefreshTokenRequest(BaseModel):
    refresh_token: str