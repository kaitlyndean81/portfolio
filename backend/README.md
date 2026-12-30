# Personal Writing Dashboard — Backend

## Overview

The backend powers the private writing and publishing dashboard. It provides an API for managing articles, organizing content, tracking publishing history, maintaining notifications, and recording analytics.

## Technology Stack

- **Python:** Backend programming language
- **FastAPI:** API framework
- **SQLAlchemy:** Database ORM
- **SQLite:** Local database
- **Pydantic:** Data validation and serialization
- **Alembic:** Database migrations
- **Pytest:** Automated testing
- **Ruff:** Linting and formatting
- **Mypy:** Static type checking

## Project Structure

```text
backend/
├── app/
│   ├── api/             # API route handlers
│   ├── core/            # Application configuration
│   ├── database/        # Database connection and sessions
│   ├── models/          # SQLAlchemy database models
│   ├── schemas/         # Pydantic validation schemas
│   └── services/        # Business logic
├── migrations/
│   └── versions/        # Database migration history
├── tests/               # Automated tests
├── main.py              # FastAPI application entry point
├── alembic.ini          # Alembic configuration
└── README.md
```

## Architecture

The backend follows a layered architecture:

1. **API layer:** Receives HTTP requests and returns responses.
2. **Service layer:** Handles application logic and database operations.
3. **Model layer:** Defines database tables and relationships.
4. **Schema layer:** Validates incoming data and structures API responses.
5. **Database layer:** Manages SQLite connections and sessions.

## API Modules

| Module | Responsibility |
|---|---|
| Articles | Create, retrieve, update, and delete articles |
| Categories | Organize articles into categories |
| Tags | Assign and manage article tags |
| Article Versions | Maintain article revision history |
| Publishing History | Track publishing activity |
| Notifications | Manage dashboard notifications |
| Analytics | Record and retrieve website analytics |

## Local Development Setup

The Python virtual environment is located in the project root rather than inside the backend folder.

From the backend directory, run:

```powershell
..\.venv\Scripts\python.exe -m uvicorn main:app --reload
```

The local API will be available at:

`http://127.0.0.1:8000`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

To stop the development server, press `Ctrl+C`.

## Database

The backend currently uses SQLite.

Database file:

`writing_dashboard.db`

Alembic manages database schema changes through migration files.

Useful commands:

```powershell
..\.venv\Scripts\python.exe -m alembic current
```

```powershell
..\.venv\Scripts\python.exe -m alembic history
```

```powershell
..\.venv\Scripts\python.exe -m alembic check
```

## Quality Checks

Run automated tests:

```powershell
..\.venv\Scripts\python.exe -m pytest
```

Run linting:

```powershell
..\.venv\Scripts\python.exe -m ruff check app migrations main.py
```

Format Python files:

```powershell
..\.venv\Scripts