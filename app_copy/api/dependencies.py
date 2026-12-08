from fastapi import Depends
from sqlalchemy.orm import Session

from app_copy.db.session import get_db
from app_copy.repositories.category import CategoryRepository
from app_copy.services.category import CategoryService


def get_category_service(db: Session = Depends(get_db)) -> CategoryService:
    repository = CategoryRepository(db)
    return CategoryService(repository, db)
