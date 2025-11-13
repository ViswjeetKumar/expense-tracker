# FILE: app/models.py
"""
SQLAlchemy database models for User and Expense entities.
Defines the database schema and relationships.
"""

from sqlalchemy import Column, Integer, String, DateTime, Numeric, ForeignKey, Text
from sqlalchemy.orm import relationship
from sqlalchemy.sql import func
from app.db import Base

class User(Base):
    """User model for authentication and expense ownership."""
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    email = Column(String(255), unique=True, index=True, nullable=False)
    hashed_password = Column(String(255), nullable=False)  # bcrypt hashed
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # One-to-many relationship: User has many Expenses
    expenses = relationship("Expense", back_populates="owner")

class Expense(Base):
    """Expense model for tracking user spending."""
    __tablename__ = "expenses"
    
    id = Column(Integer, primary_key=True, index=True)
    user_id = Column(Integer, ForeignKey("users.id"), nullable=False)  # Owner reference
    amount = Column(Numeric(10, 2), nullable=False)  # Decimal for precision
    category = Column(String(100), nullable=False)   # Expense category
    description = Column(Text)                       # Optional details
    occurred_at = Column(DateTime(timezone=True), nullable=False)  # When spent
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    # Many-to-one relationship: Expense belongs to User
    owner = relationship("User", back_populates="expenses")