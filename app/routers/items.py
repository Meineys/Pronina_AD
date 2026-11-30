import logging
from fastapi import APIRouter, HTTPException, Path, Query
from pydantic import BaseModel, Field

logger = logging.getLogger(__name__)
router = APIRouter(prefix="/items", tags=["items"])

fake_db = {1: {"name": "Foo", "price": 50.2, "is_offer": None}}


class Item(BaseModel):
    name: str = Field(..., title="Название", examples=["Телефон"])
    price: float = Field(..., gt=0, title="Цена", examples=[199.99])
    is_offer: bool | None = Field(None, title="Акционный товар")


@router.get("/{item_id}", summary="Получить товар по ID")
def read_item(
    item_id: int = Path(..., title="ID товара", ge=1),
    q: str | None = Query(None, title="Поисковый запрос", max_length=50),
):
    logger.info("GET /items/%s q=%s", item_id, q)
    if item_id not in fake_db:
        logger.warning("Item %s not found", item_id)
        raise HTTPException(status_code=404, detail="Item not found")
    return {"item_id": item_id, "item": fake_db[item_id], "q": q}


@router.post("/", response_model=Item, summary="Создать товар")
def create_item(item: Item):
    logger.info("POST /items/ name=%s", item.name)
    if any(existing["name"].lower() == item.name.lower() for existing in fake_db.values()):
        logger.warning("Duplicate item name: %s", item.name)
        raise HTTPException(status_code=400, detail="Item name must be unique")
    new_id = max(fake_db.keys(), default=0) + 1
    fake_db[new_id] = item.model_dump()
    logger.info("Created item id=%s", new_id)
    return item


@router.put("/{item_id}", response_model=Item, summary="Обновить товар")
def update_item(
    item: Item,
    item_id: int = Path(..., title="ID товара", ge=1),
):
    logger.info("PUT /items/%s name=%s", item_id, item.name)
    if item_id not in fake_db:
        logger.warning("Item %s not found for update", item_id)
        raise HTTPException(status_code=404, detail="Item not found")
    if any(
        existing_id != item_id and existing["name"].lower() == item.name.lower()
        for existing_id, existing in fake_db.items()
    ):
        logger.warning("Duplicate item name on update: %s", item.name)
        raise HTTPException(status_code=400, detail="Item name must be unique")
    fake_db[item_id] = item.model_dump()
    logger.info("Updated item id=%s", item_id)
    return item
