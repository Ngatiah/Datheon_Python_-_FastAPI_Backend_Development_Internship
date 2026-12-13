<img width="1364" height="218" alt="image" src="https://github.com/user-attachments/assets/cb930816-68fe-43ee-9ad3-713452e2a1ef" /># User Authentication & RBAC with JWT

![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![JWT](https://img.shields.io/badge/JWT-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)


A REST API that secures FastAPI endpoints with JSON Web Tokens, bcrypt password hashing, and role-based access control (RBAC), paired with a browser-based frontend console for testing auth and role permissions.

## Key features

- User registration and login
- Passwords hashed with bcrypt (passlib)
- Signed JWT access tokens (python-jose) with expiry
- OAuth2PasswordBearer security scheme
- Protected routes using `Depends(get_current_user)`
- Role-based authorization (`user` and `admin`) via a `require_role()` dependency
- Interactive frontend console (`frontend/index.html`) for registration, login, token inspection, and RBAC testing
- SQLite database with SQLAlchemy
- Automated test suite (pytest)

## Technology stack

![Python](https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white)
![FastAPI](https://img.shields.io/badge/FastAPI-009688?style=for-the-badge&logo=fastapi&logoColor=white)
![SQLAlchemy](https://img.shields.io/badge/SQLAlchemy-D71F00?style=for-the-badge&logo=sqlalchemy&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![JWT](https://img.shields.io/badge/python--jose%20(JWT)-000000?style=for-the-badge&logo=jsonwebtokens&logoColor=white)
![bcrypt](https://img.shields.io/badge/passlib%20%5Bbcrypt%5D-4B5563?style=for-the-badge&logo=letsencrypt&logoColor=white)
![HTML5](https://img.shields.io/badge/HTML5-E34F26?style=for-the-badge&logo=html5&logoColor=white)
![JavaScript](https://img.shields.io/badge/JavaScript-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black)
![Tailwind CSS](https://img.shields.io/badge/Tailwind_CSS-06B6D4?style=for-the-badge&logo=tailwindcss&logoColor=white)
![Pytest](https://img.shields.io/badge/Pytest-0A9EDC?style=for-the-badge&logo=pytest&logoColor=white)

## Project structure

```text
auth_RBAC_with_JWT/
├── main.py           # App entry point & CORS configuration
├── routes.py         # API endpoints
├── auth.py           # Hashing, JWT creation/verification, auth dependencies
├── models.py         # SQLAlchemy model + Pydantic schemas
├── database.py       # Database connection and session (SQLite auth.db)
├── create_admin.py   # Script to create or promote an admin
├── frontend/
│   └── index.html    # Browser UI for auth & RBAC testing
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

## Generate the secret key and paste it as SECRET_KEY in .env :
```
python -c "import secrets; print(secrets.token_hex(32))"

```

## Start FastAPI backend
```
uvicorn main:app --reload
```

## Serve frontend within the root directory
```
python -m http.server 5500
```

## Open frontend on browser:
```
http://localhost:5500/frontend/
```

## Creating an admin : new users register with 'user' role unless promote to admin
```
python create_admin.py
```

## API endpoints

| Method | Endpoint | Access | Description |
| :--- | :--- | :--- | :--- |
| `POST` | `/auth/register` | Public | Create an account |
| `POST` | `/auth/login` | Public | Log in and receive a JWT |
| `GET` | `/auth/me` | Authenticated | Current user's profile |
| `GET` | `/user/dashboard` | Authenticated | Any logged-in user |
| `GET` | `/admin/dashboard` | Admin only | Admin-only data |

## Testing from root project
```
pytest -v

```

The tests use a separate in-memory database, so your real data is never touched.
| # | Test | Expected |
| :--- | :--- | :--- |
| 1 | Registration (password stored hashed) | `200` |
| 2 | Valid login returns a JWT | `200` |
| 3 | Invalid login is rejected | `401` |
| 4 | Protected routes without a valid token | `401` |
| 5 | Normal user on admin endpoint | `403` |
| 6 | Admin on admin endpoint | `200` |
| 7 | Authenticated user gets own profile | `200` |


