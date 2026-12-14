# Database Persistence with SQLAlchemy & SQLite (Task 3)

## Demo & Screenshot

![Users and Notes web interface showing a user and linked note persisted with SQLAlchemy async and SQLite](frontend/Screenshot%202026-12-14%20141755.png)

A FastAPI backend and lightweight web interface implementing real database persistence with **SQLAlchemy (async)** and **SQLite** (`aiosqlite`), modeling a one-to-many relational **Users → Notes** setup that persists across server restarts.

## Tech Stack

- **Backend:** FastAPI, Uvicorn
- **ORM & Async Driver:** SQLAlchemy (`AsyncSession`, `create_async_engine`, `async_sessionmaker`), `aiosqlite`, `greenlet`
- **Validation & Schemas:** Pydantic (`BaseModel`, `EmailStr`, `ConfigDict`)
- **Frontend:** HTML, CSS, Vanilla JavaScript

## Project Structure

```text
db_persistence_with_SQLAlchemy_and_SQLite/
├── auth.db            # SQLite database file (created automatically on startup)
├── database.py        # Async engine, session factory, Base, and get_db dependency
├── main.py            # FastAPI app, startup table creation (lifespan), CORS, router
├── models.py          # User and Note SQLAlchemy ORM models (one-to-many relationship)
├── routes.py          # Async API endpoints and relational queries
├── schemas.py         # Pydantic request and response schemas
├── requirements.txt   # Project dependencies
└── frontend/
    └── index.html     # Web UI for creating users, linking notes, and viewing data

```

## Setup & Intallation
Run while in virtual environment
```
pip install -r requirements.txt
pip install aiosqlite
```

Start backend server
```
uvicorn main:app --reload
```

Serve the frontend(in separate terminal)
```
python -m http.server 5500 --directory frontend
```

## API Endpoints

- `POST /users` — Create a new user (`{"email": "user@example.com"}`)
- `GET /users` — List all users with their linked notes (`selectinload(User.notes)`)
- `POST /notes` — Create a note linked to an existing user (`{"title": "...", "content": "...", "user_id": 1}`)
- `GET /users/{user_id}/notes` — Fetch notes for a specific user via relational join