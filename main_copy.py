from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_methods=["*"],
    allow_origins="http://localhost:3000"
)

# book = ""

# class BookSchema(BaseModel):
#     book: str
    
class Category(BaseModel):
    name : str
    id : str
    
categories : list[Category] = []  
    
class CategoryCreate(BaseModel):
    name: str
    
class CategoryUpdate(BaseModel):
    name : str | None = None
    
# @app.get("/books")
# def read_book():
#     return f"Любимая книга: {book}"

# @app.post("/books")
# def create_book(payload : BookSchema):
#     global book
#     book = payload.book
#     return book

@app.get("/categories")
def read_categories():
    return categories


@app.post("/categories", status_code= status.HTTP_201_CREATED)
def create_categories(payload: CategoryCreate):
    new_category = Category(id = str(uuid4()), name = payload.name)
    categories.append(new_category)
    return new_category

@app.patch("/categories/{id}")
def update_categories(id: str, payload: CategoryUpdate):
    for cat in categories:
        if cat.id == id:
            if payload.name is not None:
                cat.name = payload.name
            return cat
        
    raise HTTPException(status_code=404, detail="Category not found")
        
        
@app.delete("/categories/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categories(id : str):
    for cat in categories:
        if cat.id == id:
            categories.remove(cat)
            return
        
    raise HTTPException(status_code=404, detail= "No catrgory was found")
            