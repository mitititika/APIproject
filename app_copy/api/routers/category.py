from fastapi import APIRouter, Depends, HTTPException, status

from app_copy.api.dependencies import get_category_service
from app_copy.services.category import CategoryService
from app_copy.schemas.category import Category, CategoryCreate, CategoryUpdate
from app_copy.core.exceptions import CategoryNotFoundError


router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)


@router.get("", response_model=list[Category])
def read_categories(
    service: CategoryService = Depends(get_category_service)
):
    return service.get_all()


@router.post("", status_code=status.HTTP_201_CREATED, response_model=Category)
def create_categories(
    payload: CategoryCreate,
    service: CategoryService = Depends(get_category_service)
):
    return service.create(payload)


@router.patch("/{id}", response_model=Category)
def update_categories(
    id: str,
    payload: CategoryUpdate,
    service: CategoryService = Depends(get_category_service)
):
    try:
        return service.update(id, payload)
    except CategoryNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))


@router.delete("/{id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_categories(
    id: str,
    service: CategoryService = Depends(get_category_service)
):
    try:
        service.delete(id)
    except CategoryNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))