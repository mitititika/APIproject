from sqlalchemy.orm import Session

from app_copy.repositories.category import CategoryRepository
from app_copy.schemas.category import Category, CategoryCreate, CategoryUpdate
from app_copy.core.exceptions import CategoryNotFoundError

class CategoryService:

    def __init__(self, repository: CategoryRepository, db: Session):
        self.repository = repository
        self.db = db

    def get_all(self) -> list[Category]:
        category_orm = self.repository.get_all()
        return [Category.model_validate(category) for category in category_orm]


    def create(self, payload: CategoryCreate) -> Category:
        category_orm = self.repository.create(name=payload.name)
        self.db.commit()
        return Category.model_validate(category_orm)


    def update(self, id: str, payload: CategoryUpdate) -> Category:
        category_for_update = self.repository.get_by_id(id)
        if category_for_update is None:
            raise CategoryNotFoundError("Такой категории не существует")
        if payload.name is not None:
            self.repository.update(category_for_update, payload.name)
        self.db.commit()
        return Category.model_validate(category_for_update)


    def delete(self, id: str) -> None:
        category_for_delete = self.repository.get_by_id(id)
        if category_for_delete is None:
            raise CategoryNotFoundError("Такой категории не существует")
        self.repository.delete(category_for_delete)
        self.db.commit()


