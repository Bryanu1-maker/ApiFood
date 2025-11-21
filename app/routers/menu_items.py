from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.menu_item import MenuItem
from app.schemas.menu_item import MenuItemCreate, MenuItemResponse

router = APIRouter(
    prefix="/menu",
    tags=["Menu / Produtos"],
)


@router.get("/", response_model=list[MenuItemResponse])
def listar_itens(db: Session = Depends(get_db)):
    itens = db.query(MenuItem).all()
    return itens


@router.post("/", response_model=MenuItemResponse)
def criar_item(item: MenuItemCreate, db: Session = Depends(get_db)):
    novo = MenuItem(
        name=item.name,
        description=item.description,
        price=item.price,
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.get("/{item_id}", response_model=MenuItemResponse)
def obter_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    return item


@router.put("/{item_id}", response_model=MenuItemResponse)
def atualizar_item(item_id: int, dados: MenuItemCreate, db: Session = Depends(get_db)):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")

    item.name = dados.name
    item.description = dados.description
    item.price = dados.price

    db.commit()
    db.refresh(item)
    return item


@router.delete("/{item_id}")
def deletar_item(item_id: int, db: Session = Depends(get_db)):
    item = db.query(MenuItem).filter(MenuItem.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Item não encontrado")
    db.delete(item)
    db.commit()
    return {"detail": "Item removido com sucesso"}
