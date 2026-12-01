from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException, status, Depends
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4
from sqlalchemy import create_engine, select
from sqlalchemy.orm import sessionmaker, DeclarativeBase, Mapped, mapped_column, Session


DATABASE_URL = "postgresql://postgres:admin@localhost:15433/postgres"
engine = create_engine(DATABASE_URL)
Sessionlocal = sessionmaker(bind=engine)


class Base(DeclarativeBase):
    id: Mapped[str] = mapped_column(primary_key= True, default= lambda: str(uuid4()))

class CategoryORM(Base):
    __tablename__ = "categories"
    name: Mapped[str]

@asynccontextmanager
async def lifespan(app: FastAPI):
    print("СТАРТУЕМ!!!")
    Base.metadata.create_all(bind=engine)
    yield
    
app = FastAPI(lifespan=lifespan)

app.add_middleware(
    CORSMiddleware,
    allow_methods=["*"],
    allow_origins={"http://localhost:3000"}
)

class Category(BaseModel):
    name : str
    id : str
    
class CategoryCreate(BaseModel):
    name: str
    
class CategoryUpdate(BaseModel):
    name : str | None = None
    

def get_db():
    db = Sessionlocal()
    try:
        yield db
    finally:
        db.close()    


def categoty_orm_to_model(category_orm: CategoryORM)-> Category:
    return Category(id = category_orm.id, name = category_orm.name)
    
@app.get("/categories")
def read_categories(db : Session = Depends(get_db)):
    category_from_db = db.scalars(select(CategoryORM)).all()
    return [categoty_orm_to_model(cat) for cat in category_from_db]

@app.post("/categories", status_code= status.HTTP_201_CREATED)
def create_categories(payload: CategoryCreate, db : Session = Depends(get_db)):
    new_category = CategoryORM(name = payload.name)
    db.add(new_category)
    db.commit()
    return categoty_orm_to_model(new_category)

@app.patch("/categories/{id}")
def update_categories(id: str, payload: CategoryUpdate, db : Session = Depends(get_db)):
    category_for_update = db.get(CategoryORM, id)
    if category_for_update is None:
        raise HTTPException(status_code=404, detail="Category not found")
    if payload.name:
        category_for_update.name = payload.name
        
    db.commit()
    return categoty_orm_to_model(category_for_update)
        
@app.delete("/categories/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categories(id : str, db : Session = Depends(get_db)):
    category_for_delete = db.get(CategoryORM, id)
    if category_for_delete is None:
        raise HTTPException(status_code=404, detail= "No catrgory was found")
    db.delete(category_for_delete)
    db.commit()
            