from fastapi import FastAPI

from database import Base, engine
from models import User
from routes import router

# Create database tables
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="User Authentication & RBAC with JWT",
    description="JWT authentication and role-based access control",
    version="1.0.0"
)

app.include_router(router)


@app.get("/")
def read_root():
    return {
        "message": "Authentication and RBAC API"
    }