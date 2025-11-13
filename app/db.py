# FILE: app/db.py
"""
Database configuration and session management for the Expense Tracker.

This module sets up SQLAlchemy database engine, session factory, and base class
for declarative models. It follows SQLAlchemy 2.0 patterns for modern async/sync usage.
"""

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.core.config import settings

# Create database engine with connection pooling and health checks
engine = create_engine(
    settings.DATABASE_URL,  # Connection URL from config
    pool_pre_ping=True,     # Verify connections before use
    future=True,            # Enable SQLAlchemy 2.0 behavior
    # echo=True,            # Uncomment for SQL query logging in development
)

# Base class for all SQLAlchemy models - provides metadata and registry
class Base(DeclarativeBase):
    pass

# Session factory - creates new database sessions
SessionLocal = sessionmaker(
    bind=engine,            # Bind to our database engine
    autoflush=False,        # Manual flush control
    autocommit=False,       # Use explicit transactions
    expire_on_commit=False, # Keep objects usable after commit
    future=True,            # SQLAlchemy 2.0 style sessions
)

def get_db():
    """
    Dependency function for FastAPI to provide database sessions.
    
    Yields:
        Session: Database session that auto-closes after request completion
        
    Usage in FastAPI:
        @app.get("/items")
        def read_items(db: Session = Depends(get_db)):
            return db.query(Item).all()
    """
    db = SessionLocal()
    try:
        yield db  # Provide session to route handler
    finally:
        db.close()  # Ensure session is closed even if error occurs