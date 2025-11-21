from pydantic import BaseModel, ConfigDict
from typing import Optional


class ProductBase(BaseModel):
    nome: str
    descricao: Optional[str] = None
    preco: float
    imagem_url: Optional[str] = None
    disponivel: bool = True


class ProductCreate(ProductBase):
    pass


class ProductUpdate(BaseModel):
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    imagem_url: Optional[str] = None
    disponivel: Optional[bool] = None


class ProductResponse(ProductBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
