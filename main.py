from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from uuid import uuid4

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins="http://localhost:3000",
    allow_methods=["*"]
)

class TaskSchema(BaseModel):
    id : str
    title : str
    complited : bool    

class TaskCreateSchema(BaseModel):
    title : str

tasks : list[TaskSchema] = []


@app.get("/tasks")
def read_tasks() -> list[TaskSchema]:
    return tasks


@app.post("/tasks")
def create_task(payload : TaskCreateSchema) -> TaskSchema:
    new_task = TaskSchema(id = str(uuid4()), title= payload.title, complited= False)
    tasks.append(new_task)
    
    return new_task