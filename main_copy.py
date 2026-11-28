from fastapi import FastAPI
from pydantic import BaseModel
from uuid import uuid4

app = FastAPI()

book = ""

class BookSchema(BaseModel):
    book: str
    
@app.get("/books")
def read_book():
    return f"Любимая книга: {book}"

@app.post("/books")
def create_book(payload : BookSchema):
    global book
    book += payload.book
    return book