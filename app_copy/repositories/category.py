from sqlalchemy import select
from sqlalchemy.orm import Session

from app_copy.models.category import CategoryORM


class CategoryRepository:

    def __init__(self, db: Session):
        self.db = db

    def get_all(self):
        return self.db.scalars(select(CategoryORM)).all()

    def get_by_id(self, id: str) -> CategoryORM | None:
        return self.db.get(CategoryORM, id)

    def create(self, name: str) -> CategoryORM:
        new_category = CategoryORM(name=name)
        self.db.add(new_category)
        return new_category

    def update(self, category: CategoryORM, name: str) -> CategoryORM:
        category.name = name
        return category

    def delete(self, category: CategoryORM) -> None:
        self.db.delete(category)