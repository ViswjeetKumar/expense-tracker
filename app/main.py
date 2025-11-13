# FILE: app/main.py
"""
Main FastAPI application setup and configuration.

This module initializes the Expense Tracker API with all routers, middleware,
and database setup. It serves as the entry point for the application.
"""

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.db import engine, Base
from app.core.config import settings
from app.routers import auth, expenses
import os

# Create database tables on application startup
# Note: In production, use proper migration tools like Alembic instead
Base.metadata.create_all(bind=engine)

# Initialize FastAPI application with metadata
app = FastAPI(
    title="Expense Tracker API",
    description="A secure expense tracking API with JWT authentication",
    version="1.0.0"
)

# CORS middleware configuration
# Allows frontend to communicate with API from different origins
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # WARNING: Allow all origins - restrict in production!
    allow_credentials=True,  # Allow cookies and authentication headers
    allow_methods=["*"],     # Allow all HTTP methods (GET, POST, PUT, etc.)
    allow_headers=["*"],     # Allow all headers
)

# Serve static frontend files
# Mounts the frontend directory to serve HTML, CSS, and JS files
app.mount("/frontend", StaticFiles(directory="frontend", html=True), name="frontend")

# Include API routers with prefix
# All routes will be prefixed with /api
app.include_router(auth.router, prefix="/api")      # Authentication endpoints
app.include_router(expenses.router, prefix="/api")  # Expense management endpoints

# Health check endpoints for monitoring and load balancers
@app.get("/")
def health_check():
    """Root endpoint for basic health checking."""
    return {"status": "ok"}

@app.get("/api/")
def api_health_check():
    """API-specific health check endpoint."""
    return {"status": "api_ok"}

# Application entry point for development server
if __name__ == "__main__":
    import uvicorn
    # Start Uvicorn server with hot reload for development
    uvicorn.run(
        app, 
        host="0.0.0.0",  # Bind to all network interfaces
        port=8000        # Listen on port 8000
    )