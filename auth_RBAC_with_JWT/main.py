from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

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

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        # "*", #restrict to from frontend in production
        "https://auth-rbac-with-jwt-frontend.onrender.com/",
        "http://localhost:5500",
        "http://127.0.0.1:5500",
        ], 
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(router)


@app.get("/")
def read_root():
    return {
        "message": "Authentication and RBAC API"
    }