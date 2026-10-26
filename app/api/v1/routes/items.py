from fastapi import APIRouter, HTTPException, status

from app.schemas.item import ItemCreate, ItemRead, ItemUpdate
from app.services.item_service import (
    create_item,
    delete_item,
    get_item,
    list_items,
    update_item,
)

router = APIRouter()


@router.get("", response_model=list[ItemRead])
def get_items() -> list[ItemRead]:
    return list_items()


@router.get("/{item_id}", response_model=ItemRead)
def read_item(item_id: int) -> ItemRead:
    item = get_item(item_id)
    if item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return item


@router.post("", response_model=ItemRead, status_code=status.HTTP_201_CREATED)
def create_new_item(item: ItemCreate) -> ItemRead:
    return create_item(item)


@router.put("/{item_id}", response_model=ItemRead)
def update_existing_item(item_id: int, item: ItemUpdate) -> ItemRead:
    updated_item = update_item(item_id, item)
    if updated_item is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
    return updated_item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_existing_item(item_id: int) -> None:
    deleted = delete_item(item_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Item not found")
