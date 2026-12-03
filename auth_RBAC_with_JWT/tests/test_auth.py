"""
Tests for JWT authentication and role-based access control.

Run from the project root:
    pytest -v

Uses a separate in-memory SQLite database, so your real auth.db is never touched.
"""
import os
import sys

# Make the project root importable and make sure auth.py has a SECRET_KEY
# (must happen before importing the app).
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))
os.environ.setdefault("SECRET_KEY", "test-secret-key-for-pytest-only")

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from main import app
from database import Base, get_db
from models import User
from auth import get_password_hash

# ---------- Test database setup ----------

test_engine = create_engine(
    "sqlite://",  # in-memory
    connect_args={"check_same_thread": False},
    poolclass=StaticPool,  # one shared connection so all sessions see the same data
)
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=test_engine)


def override_get_db():
    db = TestingSessionLocal()
    try:
        yield db
    finally:
        db.close()


app.dependency_overrides[get_db] = override_get_db


@pytest.fixture(autouse=True)
def fresh_db():
    """Give every test a clean, empty database."""
    Base.metadata.create_all(bind=test_engine)
    yield
    Base.metadata.drop_all(bind=test_engine)


@pytest.fixture
def client():
    return TestClient(app)


# ---------- Helpers ----------

USER = {"username": "testuser", "password": "userpass123"}
ADMIN = {"username": "testadmin", "password": "adminpass123"}


def register(client, creds=USER):
    return client.post("/auth/register", json=creds)


def login(client, creds=USER):
    # /auth/login uses OAuth2PasswordRequestForm, so it expects FORM data, not JSON
    return client.post("/auth/login", data=creds)


def auth_header(token):
    return {"Authorization": f"Bearer {token}"}


@pytest.fixture
def user_token(client):
    register(client)
    return login(client).json()["access_token"]


@pytest.fixture
def admin_token(client):
    # Insert the admin directly, the same way create_admin.py does
    db = TestingSessionLocal()
    db.add(User(
        username=ADMIN["username"],
        hashed_password=get_password_hash(ADMIN["password"]),
        role="admin",
    ))
    db.commit()
    db.close()
    return login(client, ADMIN).json()["access_token"]


# ---------- 1 & 2. Registration and valid login (already checked in Swagger) ----------

def test_register_success(client):
    res = register(client)
    assert res.status_code == 200
    body = res.json()
    assert body["username"] == USER["username"]
    assert body["role"] == "user"
    assert "password" not in body and "hashed_password" not in body


def test_password_is_hashed(client):
    register(client)
    db = TestingSessionLocal()
    stored = db.query(User).filter(User.username == USER["username"]).first()
    db.close()
    assert stored.hashed_password != USER["password"]
    assert stored.hashed_password.startswith("$2")  # bcrypt hash


def test_register_duplicate_username(client):
    register(client)
    res = register(client)
    assert res.status_code == 400
    assert res.json()["detail"] == "Username already exists"


def test_login_success(client):
    register(client)
    res = login(client)
    assert res.status_code == 200
    body = res.json()
    assert body["token_type"] == "bearer"
    assert body["access_token"]


# ---------- 3. Invalid login -> 401 ----------

def test_login_wrong_password(client):
    register(client)
    res = login(client, {"username": USER["username"], "password": "wrongpass"})
    assert res.status_code == 401
    assert res.json()["detail"] == "Invalid username or password"


def test_login_nonexistent_user(client):
    res = login(client, {"username": "ghost", "password": "whatever"})
    assert res.status_code == 401


# ---------- 4. Protected routes without a (valid) token -> 401 ----------

@pytest.mark.parametrize("path", ["/auth/me", "/user/dashboard", "/admin/dashboard"])
def test_protected_route_without_token(client, path):
    res = client.get(path)
    assert res.status_code == 401


@pytest.mark.parametrize("path", ["/auth/me", "/user/dashboard", "/admin/dashboard"])
def test_protected_route_with_invalid_token(client, path):
    res = client.get(path, headers=auth_header("not.a.real.token"))
    assert res.status_code == 401


# ---------- 5. Normal user cannot access admin endpoint -> 403 ----------

def test_user_cannot_access_admin(client, user_token):
    res = client.get("/admin/dashboard", headers=auth_header(user_token))
    assert res.status_code == 403
    assert res.json()["detail"] == "Insufficient permissions"


def test_user_can_access_user_dashboard(client, user_token):
    res = client.get("/user/dashboard", headers=auth_header(user_token))
    assert res.status_code == 200
    assert res.json()["role"] == "user"


# ---------- 6. Admin can access admin endpoint -> 200 ----------

def test_admin_can_access_admin(client, admin_token):
    res = client.get("/admin/dashboard", headers=auth_header(admin_token))
    assert res.status_code == 200
    body = res.json()
    assert body["message"] == "Admin access granted"
    assert body["role"] == "admin"


# ---------- 7. Authenticated user can get own profile -> 200 ----------

def test_profile_access(client, user_token):
    res = client.get("/auth/me", headers=auth_header(user_token))
    assert res.status_code == 200
    body = res.json()
    assert body["username"] == USER["username"]
    assert body["role"] == "user"
    assert "hashed_password" not in body