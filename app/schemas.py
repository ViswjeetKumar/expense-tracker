# FILE: app/schemas.py
"""
Pydantic schemas for request/response validation and serialization.
Defines API data structures separate from database models.
"""

from pydantic import BaseModel, EmailStr, ConfigDict
from datetime import datetime
from decimal import Decimal
from typing import Optional

# User Schemas
class UserBase(BaseModel):
    email: EmailStr  # Email validation built-in

class UserCreate(UserBase):
    password: str  # Plain text password for registration

class User(UserBase):
    id: int
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)  # ORM mode for SQLAlchemy

# Authentication Schemas
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenData(BaseModel):
    email: Optional[str] = None  # JWT token payload

# Expense Schemas
class ExpenseBase(BaseModel):
    amount: Decimal  # Avoid float precision issues
    category: str
    description: Optional[str] = None
    occurred_at: datetime

class ExpenseCreate(ExpenseBase):
    pass  # Same as base for creation

class ExpenseUpdate(BaseModel):
    # All fields optional for PATCH operations
    amount: Optional[Decimal] = None
    category: Optional[str] = None
    description: Optional[str] = None
    occurred_at: Optional[datetime] = None

class Expense(ExpenseBase):
    id: int
    user_id: int  # Owner reference
    created_at: datetime
    model_config = ConfigDict(from_attributes=True)  # ORM compatibility

class MonthlySummary(BaseModel):
    month: str  # Format: YYYY-MM
    total: Decimal  # Sum of expenses for the month