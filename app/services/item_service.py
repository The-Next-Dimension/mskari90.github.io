from app.database import store
from app.schemas.item import ItemCreate, ItemRead, ItemUpdate


def list_items() -> list[ItemRead]:
    return [ItemRead(id=item_id, **payload) for item_id, payload in sorted(store.items.items())]


def get_item(item_id: int) -> ItemRead | None:
    item = store.items.get(item_id)
    if item is None:
        return None
    return ItemRead(id=item_id, **item)


def create_item(item: ItemCreate) -> ItemRead:
    item_id = store.next_id
    store.items[item_id] = item.model_dump()
    store.next_id += 1
    return ItemRead(id=item_id, **store.items[item_id])


def update_item(item_id: int, item: ItemUpdate) -> ItemRead | None:
    current = store.items.get(item_id)
    if current is None:
        return None

    updated = {**current}
    for field_name, value in item.model_dump(exclude_unset=True).items():
        if value is not None:
            updated[field_name] = value

    store.items[item_id] = updated
    return ItemRead(id=item_id, **updated)


def delete_item(item_id: int) -> bool:
    if item_id not in store.items:
        return False
    del store.items[item_id]
    return True
