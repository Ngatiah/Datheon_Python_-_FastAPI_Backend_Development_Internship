from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import selectinload

from database import get_db
from models import Note, User
from schemas import NoteCreate, NoteResponse, UserCreate, UserResponse

router = APIRouter()


@router.post("/users", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
async def create_user(payload: UserCreate, db: AsyncSession = Depends(get_db)):
    existing = await db.execute(select(User).where(User.email == payload.email))
    if existing.scalar_one_or_none():
        raise HTTPException(status_code=400, detail="Email already registered")

    user = User(email=payload.email)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return user


@router.get("/users", response_model=list[UserResponse])
async def list_users_with_notes(db: AsyncSession = Depends(get_db)):
    result = await db.execute(select(User).options(selectinload(User.notes)))
    return result.scalars().all()


@router.post("/notes", response_model=NoteResponse, status_code=status.HTTP_201_CREATED)
async def create_note(payload: NoteCreate, db: AsyncSession = Depends(get_db)):
    user_result = await db.execute(select(User).where(User.id == payload.user_id))
    user = user_result.scalar_one_or_none()
    if not user:
        raise HTTPException(status_code=404, detail="User not found")

    note = Note(title=payload.title, content=payload.content, user_id=payload.user_id)
    db.add(note)
    await db.commit()
    await db.refresh(note)
    return note


@router.get("/users/{user_id}/notes", response_model=list[NoteResponse])
async def get_user_notes(user_id: int, db: AsyncSession = Depends(get_db)):
    stmt = (
        select(Note)
        .join(User, Note.user_id == User.id)
        .where(User.id == user_id)
    )
    result = await db.execute(stmt)
    return result.scalars().all()