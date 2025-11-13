# FILE: app/core/config.py
"""
Configuration settings for the Expense Tracker application.

This module handles all environment variables and application settings using Pydantic.
It provides a centralized configuration management system that reads from environment
variables with fallback defaults for development.

Key Features:
- Environment variable validation with type safety
- Automatic .env file loading
- Database URL construction with proper password encoding
- JWT configuration for authentication
"""

import os
from pydantic_settings import BaseSettings
from urllib.parse import quote_plus


class Settings(BaseSettings):
    """
    Application settings configuration using Pydantic BaseSettings.
    
    This class defines all configurable parameters for the application with
    their types, defaults, and validation rules. Environment variables take
    precedence over default values.
    """
    
    # Database Configuration
    POSTGRES_HOST: str = "127.0.0.1"  # Database server hostname
    POSTGRES_PORT: str = "5433"       # Database server port
    POSTGRES_USER: str = "postgres"   # Database username
    POSTGRES_PASSWORD: str = "postgres"  # Database password (should be secure in production)
    POSTGRES_DB: str = "expenses"     # Database name

    # JWT Authentication Configuration
    SECRET_KEY: str = (
        "2cbb0f1b6c981e6ad7e17a0f48c38b7db0466e347977f2e05eeb64bdfcf6166a"
    )  # Secret key for JWT token signing - MUST be changed in production!
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 120  # Token expiration time in minutes
    ALGORITHM: str = "HS256"  # JWT signing algorithm

    # Application Environment
    ENV: str = "dev"  # Environment: 'dev', 'staging', 'production'

    class Config:
        """Pydantic configuration for settings class."""
        env_file = ".env"  # Load environment variables from .env file
        env_file_encoding = "utf-8"  # Encoding for .env file

    @property
    def DATABASE_URL(self) -> str:
        """
        Constructs and returns the SQLAlchemy database connection URL.
        
        The password is properly URL-encoded to handle special characters.
        Uses psycopg (async) driver for PostgreSQL connection.
        
        Returns:
            str: Complete database connection URL in SQLAlchemy format
        """
        # URL-encode the password to handle special characters safely
        pw = quote_plus(self.POSTGRES_PASSWORD)
        
        # Construct the database URL with encoded password
        return (
            f"postgresql+psycopg://{self.POSTGRES_USER}:"
            f"{pw}@{self.POSTGRES_HOST}:{self.POSTGRES_PORT}/{self.POSTGRES_DB}"
        )


# Global settings instance - import this throughout the application
settings = Settings()