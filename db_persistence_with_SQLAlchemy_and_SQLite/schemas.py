from datetime import datetime
from pydantic import BaseModel, ConfigDict, EmailStr

class NoteBase(BaseModel):
    title: str
    content: str

class NoteCreate(NoteBase):
    user_id: int


class NoteResponse(NoteBase):
    id: int
    user_id: int
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)

class UserCreate(BaseModel):
    email: EmailStr

class UserResponse(BaseModel):
    id: int
    email: str
    created_at: datetime
    notes: list[NoteResponse] = []

    model_config = ConfigDict(from_attributes=True)