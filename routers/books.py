from enum import Enum
from typing import Optional

from fastapi import APIRouter, HTTPException, Query, Path

router = APIRouter(prefix="/books", tags=["Books"])


class Genre(str, Enum):
    fiction = "fiction"
    nonfiction = "nonfiction"
    science = "science"
    history = "history"


class SortBy(str, Enum):
    title = "title"
    year = "year"


books = [
    {"id": 1, "title": "1984", "genre": "fiction", "year": 1949},
    {"id": 2, "title": "Sapiens", "genre": "nonfiction", "year": 2011},
    {"id": 3, "title": "A Brief History of Time", "genre": "science", "year": 1988},
    {"id": 4, "title": "The Guns of August", "genre": "history", "year": 1962},
    {"id": 5, "title": "Brave New World", "genre": "fiction", "year": 1932},
    {"id": 6, "title": "The Selfish Gene", "genre": "science", "year": 1976},
    {"id": 7, "title": "Educated", "genre": "nonfiction", "year": 2018},
    {"id": 8, "title": "The Wright Brothers", "genre": "history", "year": 2015},
]


@router.get("/")
def list_books(
    genre: Optional[Genre] = None,
    min_year: Optional[int] = Query(None, gt=0),
    max_year: Optional[int] = None,
    search: Optional[str] = Query(None, min_length=1),
    skip: int = Query(0, ge=0),
    limit: int = Query(10, ge=1, le=25),
):
    results = books.copy()

    if genre:
        results = [book for book in results if book["genre"] == genre]

    if min_year is not None:
        results = [book for book in results if book["year"] >= min_year]

    if max_year is not None:
        results = [book for book in results if book["year"] <= max_year]

    if search:
        results = [
            book
            for book in results
            if search.lower() in book["title"].lower()
        ]

    return results[skip : skip + limit]


@router.get("/{book_id}")
def get_book(
    book_id: int = Path(..., gt=0)
):
    for book in books:
        if book["id"] == book_id:
            return book

    raise HTTPException(status_code=404, detail="Book not found")


@router.get("/genre/{genre}")
def get_books_by_genre(
    genre: Genre,
    sort_by: Optional[SortBy] = None,
):
    results = [book for book in books if book["genre"] == genre]

    if sort_by == SortBy.title:
        results.sort(key=lambda x: x["title"])

    elif sort_by == SortBy.year:
        results.sort(key=lambda x: x["year"])

    return results

