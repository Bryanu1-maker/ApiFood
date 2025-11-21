# app/schemas/menu_item.py
from pydantic import BaseModel


class MenuItemBase(BaseModel):
    name: str
    description: str | None = None
    price: float


class MenuItemCreate(MenuItemBase):
    """Usado no POST (criar produto)."""
    pass


class MenuItemUpdate(MenuItemBase):
    """Usado no PUT (atualizar produto)."""
    pass


class MenuItemResponse(MenuItemBase):
    """Usado nas respostas da API."""
    id: int

    class Config:
        orm_mode = True  # permite ler dados vindos do SQLAlchemy
