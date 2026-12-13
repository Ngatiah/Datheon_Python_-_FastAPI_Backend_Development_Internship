# User Authentication & RBAC with JWT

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
