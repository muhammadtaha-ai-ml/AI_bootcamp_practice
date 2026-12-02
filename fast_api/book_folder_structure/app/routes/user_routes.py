from fastapi import APIRouter, HTTPException

from app.schemas.user_schemas import Book, BookIn


router = APIRouter()

books: dict[int, Book] = {}


def new_id() -> int:
    return max(books, default=0) + 1



@router.get("/")
def home():
    return {"message": "BookShelf API is running! Go to /docs"}




@router.get("/books")
def get_all_books():
    return list(books.values())


@router.get("/books/{book_id}")
def get_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")
    
    return books[book_id]



@router.post("/books", status_code=201)
def create_book(book_in: BookIn):

    book_id = new_id()

    book = Book(
        id=book_id,
        **book_in.model_dump()
    )

    books[book.id] = book

    return book


@router.put("/books/{book_id}")
def update_book(book_id: int, book_in: BookIn):

    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")

    book = Book(
        id=book_id,
        **book_in.model_dump()
    )

    books[book_id] = book

    return book



@router.delete("/books/{book_id}")
def delete_book(book_id: int):
    if book_id not in books:
        raise HTTPException(status_code=404, detail="Book not found")

    del books[book_id]
    return {"message": "Book deleted"}    



