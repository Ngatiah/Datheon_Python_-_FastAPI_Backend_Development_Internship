from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from routes import router as books_router

app = FastAPI(
    title="BookStore REST API with Pydantic Validation",
    description="Practicing CRUD operations",
    version="0.1.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(books_router)

@app.get("/health", tags=["Health"])
async def health_check() -> dict[str, str]:
    return {"status": "ok"}