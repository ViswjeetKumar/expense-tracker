# FILE: README.md
# Expense Tracker

A full-stack expense tracking application with FastAPI backend and vanilla JavaScript frontend.

## Features

- User registration and login with JWT authentication
- Add, view, update, and delete expenses
- Filter expenses by month and category
- Monthly expense summaries
- Secure user-scoped data access

## Tech Stack

- **Backend**: FastAPI, SQLAlchemy 2.0, PostgreSQL, JWT
- **Frontend**: Vanilla HTML/CSS/JavaScript
- **Database**: PostgreSQL
- **Authentication**: JWT with bcrypt password hashing

## Quick Start

### Option 1: Run PostgreSQL with Docker (Recommended for Dev)

1. **Start PostgreSQL database:**
   ```bash
   docker-compose -f docker-compose.db.yml up -d