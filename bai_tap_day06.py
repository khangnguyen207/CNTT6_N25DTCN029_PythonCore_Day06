from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class BookCreate(BaseModel):
    title: str
    author: str
    price: float
    pages: int

class BookResponse(BookCreate):
    id: int


book = {
  "title": "Dế Mèn Phiêu Lưu Ký",
  "author": "Tô Hoài",
  "price": 45000,
  "pages": 200
}

books_db = []
book_id_counter = 1

@app.post("/books", tags= ["Books"])
def add_books(book : BookCreate):
    global book_id_counter
    new_book = {
        "id" : book_id_counter,
        "title": book.title,
        "author": book.author,
        "price": book.price,
        "pages": book.pages
    }
    books_db.append(new_book)
    book_id_counter += 1
    return new_book

@app.get("/books/{id}", response_model= BookResponse, tags= ["Books"])
def get_book_by_id(id : int):
    for book in books_db:
        if id == book.get("id"):
            return book
    else:
        raise HTTPException(
            status_code= 404,
            detail= "Book Not Found!"
        )
        