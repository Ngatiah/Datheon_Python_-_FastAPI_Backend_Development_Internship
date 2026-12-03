from sqlalchemy import Column, Integer, String
from pydantic import BaseModel, ConfigDict
from database import Base

# SQLAlchemy database model
class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True, nullable=False)
    hashed_password = Column(String, nullable=False)
    role = Column(String, default="user", nullable=False)


# Pydantic registration schema
class UserCreate(BaseModel):
    username: str
    password: str


# Pydantic response schema
class UserResponse(BaseModel):
    id: int
    username: str
    role: str

    model_config = ConfigDict(from_attributes=True)


# Token response schema
class Token(BaseModel):
    access_token: str
    token_type: str


# Token identity schema
class TokenData(BaseModel):
    username: str
