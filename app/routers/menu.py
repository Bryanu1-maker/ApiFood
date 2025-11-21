# app/routers/menu.py
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.menu_item import MenuItem
from app.schemas.menu_item import (
    MenuItemCreate,
    MenuItemUpdate,
    MenuItemResponse,
)

# prefixo /produtos e grupo "Produtos" no Swagger
router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"],
)


@router.get("/", response_model=list[MenuItemResponse])
def listar_produtos(db: Session = Depends(get_db)):
    """Lista todos os produtos do cardápio."""
    return db.query(MenuItem).all()


@router.get("/{produto_id}", response_model=MenuItemResponse)
def obter_produto(produto_id: int, db: Session = Depends(get_db)):
    """Busca um produto pelo ID."""
    produto = db.query(MenuItem).filter(MenuItem.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto


@router.post("/", response_model=MenuItemResponse, status_code=201)
def criar_produto(item: MenuItemCreate, db: Session = Depends(get_db)):
    """Cria um novo produto."""
    novo = MenuItem(
        name=item.name,
        description=item.description,
        price=item.price,
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.put("/{produto_id}", response_model=MenuItemResponse)
def atualizar_produto(
    produto_id: int,
    item: MenuItemUpdate,
    db: Session = Depends(get_db),
):
    """Atualiza um produto existente."""
    produto = db.query(MenuItem).filter(MenuItem.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    produto.name = item.name
    produto.description = item.description
    produto.price = item.price

    db.commit()
    db.refresh(produto)
    return produto


@router.delete("/{produto_id}", status_code=204)
def deletar_produto(produto_id: int, db: Session = Depends(get_db)):
    """Remove um produto do cardápio."""
    produto = db.query(MenuItem).filter(MenuItem.id == produto_id).first()
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")

    db.delete(produto)
    db.commit()
    # 204 = sem conteúdo na resposta
    return None
