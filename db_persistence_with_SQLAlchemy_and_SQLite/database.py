from sqlalchemy.ext.asyncio import create_async_engine, async_sessionmaker, AsyncSession
from sqlalchemy.orm import DeclarativeBase

# Async SQLite URL 
DATABASE_URL = "sqlite+aiosqlite:///./auth.db"

# Create async database engine
engine = create_async_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)

# Create async session factory
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False,
    autoflush=False,
)

# Base class for database models
class Base(DeclarativeBase):
    pass


# Async database dependency for FastAPI
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session