from pydantic import BaseModel, Field, EmailStr


class BookIn(BaseModel):
    """What the user SENDS us. No id -- we create the id ourselves."""
    title: str
    author: str
    year: int


class Book(BookIn):
    """What we STORE and SEND BACK. Same as BookIn, plus an id."""
    id: int