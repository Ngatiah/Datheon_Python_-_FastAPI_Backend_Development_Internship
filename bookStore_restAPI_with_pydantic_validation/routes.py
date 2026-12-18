from datetime import datetime, timezone
from decimal import Decimal

from fastapi import APIRouter, HTTPException, Query, Response, status
from models import Book, BookCreate, BookUpdate

router = APIRouter(prefix="/books", tags=["Books"])

books_db: dict[int, Book] = {}
next_book_id: int = 1


def _normalize_isbn(isbn: str) -> str:
    return isbn.replace("-", "").replace(" ", "").strip().upper()


def _isbn_exists(isbn: str, exclude_book_id: int | None = None) -> bool:
    target = _normalize_isbn(isbn)
    return any(
        book_id != exclude_book_id and _normalize_isbn(book.isbn) == target
        for book_id, book in books_db.items()
    )


@router.post("", response_model=Book, status_code=status.HTTP_201_CREATED)
async def create_book(payload: BookCreate) -> Book:
    global next_book_id

    if _isbn_exists(payload.isbn):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A book with ISBN '{payload.isbn}' already exists.",
        )

    now = datetime.now(timezone.utc)
    book = Book(
        id=next_book_id,
        created_at=now,
        updated_at=now,
        **payload.model_dump(),
    )
    books_db[next_book_id] = book
    next_book_id += 1
    return book


@router.get("", response_model=list[Book], status_code=status.HTTP_200_OK)
async def list_books(
    author: str | None = Query(default=None, min_length=1),
    genre: str | None = Query(default=None, min_length=1),
    published_year: int | None = Query(default=None, ge=1000, le=2100),
    min_price: Decimal | None = Query(default=None, gt=0),
    max_price: Decimal | None = Query(default=None, gt=0),
    in_stock: bool | None = Query(default=None),
) -> list[Book]:
    if min_price is not None and max_price is not None and min_price > max_price:
        raise HTTPException(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="min_price cannot be greater than max_price.",
        )

    results = list(books_db.values())

    if author is not None:
        author_q = author.strip().lower()
        results = [b for b in results if author_q in b.author.lower()]

    if genre is not None:
        genre_q = genre.strip().lower()
        results = [b for b in results if b.genre and genre_q in b.genre.lower()]

    if published_year is not None:
        results = [b for b in results if b.published_year == published_year]

    if min_price is not None:
        results = [b for b in results if b.price >= min_price]

    if max_price is not None:
        results = [b for b in results if b.price <= max_price]

    if in_stock is True:
        results = [b for b in results if b.stock > 0]
    elif in_stock is False:
        results = [b for b in results if b.stock == 0]

    return results


@router.get("/{book_id}", response_model=Book, status_code=status.HTTP_200_OK)
async def get_book(book_id: int) -> Book:
    book = books_db.get(book_id)
    if book is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found.",
        )
    return book


@router.put("/{book_id}", response_model=Book, status_code=status.HTTP_200_OK)
async def replace_book(book_id: int, payload: BookCreate) -> Book:
    existing = books_db.get(book_id)
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found.",
        )

    if _isbn_exists(payload.isbn, exclude_book_id=book_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A book with ISBN '{payload.isbn}' already exists.",
        )

    updated = Book(
        id=book_id,
        created_at=existing.created_at,
        updated_at=datetime.now(timezone.utc),
        **payload.model_dump(),
    )
    books_db[book_id] = updated
    return updated


@router.patch("/{book_id}", response_model=Book, status_code=status.HTTP_200_OK)
async def update_book(book_id: int, payload: BookUpdate) -> Book:
    existing = books_db.get(book_id)
    if existing is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found.",
        )

    updates = payload.model_dump(exclude_unset=True)
    if "isbn" in updates and _isbn_exists(updates["isbn"], exclude_book_id=book_id):
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"A book with ISBN '{updates['isbn']}' already exists.",
        )

    updated = existing.model_copy(
        update={
            **updates,
            "updated_at": datetime.now(timezone.utc),
        }
    )
    books_db[book_id] = updated
    return updated


@router.delete("/{book_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_book(book_id: int) -> Response:
    if books_db.pop(book_id, None) is None:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Book with id {book_id} not found.",
        )
    return Response(status_code=status.HTTP_204_NO_CONTENT)