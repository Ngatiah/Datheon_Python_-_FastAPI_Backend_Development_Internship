# User Authentication & RBAC with JWT

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)


A REST API that secures FastAPI endpoints with JSON Web Tokens, bcrypt password hashing, and role-based access control (RBAC).

## Key features

- User registration and login
- Passwords hashed with bcrypt (passlib)
- Signed JWT access tokens (python-jose) with expiry
- OAuth2PasswordBearer security scheme
- Protected routes using `Depends(get_current_user)`
- Role-based authorization (`user` and `admin`) via a `require_role()` dependency
- SQLite database with SQLAlchemy
- Automated test suite (pytest)

## Technology stack

Python · FastAPI · SQLAlchemy · SQLite · python-jose · passlib[bcrypt] · pytest

## Project structure

```
auth_RBAC_with_JWT/
├── main.py           # App entry point
├── routes.py         # API endpoints
├── auth.py           # Hashing, JWT creation/verification, auth dependencies
├── models.py         # SQLAlchemy model + Pydantic schemas
├── database.py       # Database connection and session
├── create_admin.py   # Script to create or promote an admin
├── tests/
│   └── test_auth.py  # Authentication & authorization tests
├── .env.example
└── requirements.txt
```

## Setup

```powershell
# Clone the repository
git clone <your-repository-url>
cd auth_RBAC_with_JWT

# Create and activate a virtual environment (PowerShell)
python -m venv .venv
.\.venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Create your environment file
Copy-Item .env.example .env
```

Generate a secret key and paste it as `SECRET_KEY` in `.env`:

```powershell
python -c "import secrets; print(secrets.token_hex(32))"
```

## Running the API

```powershell
uvicorn main:app --reload
```

Interactive docs: http://127.0.0.1:8000/docs

### Creating an admin

New users register with the `user` role. To create an admin (or promote an existing user):

```powershell
python create_admin.py
```

## API endpoints

| Method | Endpoint | Access | Description |
|---|---|---|---|
| POST | `/auth/register` | Public | Create an account |
| POST | `/auth/login` | Public | Log in and receive a JWT |
| GET | `/auth/me` | Authenticated | Current user's profile |
| GET | `/user/dashboard` | Authenticated | Any logged-in user |
| GET | `/admin/dashboard` | Admin only | Admin-only data |

Send the token in the header: `Authorization: Bearer <token>`

## Testing (run it from the root project - ensure virtual environment is active)

```powershell
pytest -v
```

The tests use a separate in-memory database, so your real data is never touched.

| # | Test | Expected |
|---|---|---|
| 1 | Registration (password stored hashed) | 200 |
| 2 | Valid login returns a JWT | 200 |
| 3 | Invalid login is rejected | 401 |
| 4 | Protected routes without a valid token | 401 |
| 5 | Normal user on admin endpoint | 403 |
| 6 | Admin on admin endpoint | 200 |
| 7 | Authenticated user gets own profile | 200 |

Result: **16 passed**.