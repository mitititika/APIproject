from app.services.task import TaskService
from sqlalchemy.orm import Session
from fastapi import Depends
from app.db.session import get_db


def get_task_service(db: Session = Depends(get_db)):
    return TaskService(db)
    