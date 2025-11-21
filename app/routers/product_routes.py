from typing import List
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.product import Product
from app.schemas.product import (
    ProductCreate,
    ProductResponse,
    ProductUpdate,
)

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"],
)


@router.post(
    "",
    response_model=ProductResponse,
    status_code=status.HTTP_201_CREATED,
)
def criar_produto(produto: ProductCreate, db: Session = Depends(get_db)):
    db_produto = Product(**produto.model_dump())
    db.add(db_produto)
    db.commit()
    db.refresh(db_produto)
    return db_produto


@router.get("", response_model=List[ProductResponse])
def listar_produtos(db: Session = Depends(get_db)):
    return db.query(Product).all()


@router.get("/{id_produto}", response_model=ProductResponse)
def obter_produto(id_produto: int, db: Session = Depends(get_db)):
    produto = db.query(Product).filter(Product.id == id_produto).first()
    if not produto:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )
    return produto


@router.put("/{id_produto}", response_model=ProductResponse)
def atualizar_produto(
    id_produto: int,
    produto_atualizado: ProductUpdate,
    db: Session = Depends(get_db),
):
    produto_db = db.query(Product).filter(Product.id == id_produto).first()
    if not produto_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )

    dados = produto_atualizado.model_dump(exclude_unset=True)
    for campo, valor in dados.items():
        setattr(produto_db, campo, valor)

    db.commit()
    db.refresh(produto_db)
    return produto_db


@router.delete("/{id_produto}")
def deletar_produto(id_produto: int, db: Session = Depends(get_db)):
    produto_db = db.query(Product).filter(Product.id == id_produto).first()
    if not produto_db:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Produto não encontrado",
        )

    db.delete(produto_db)
    db.commit()
    return {"detail": "Produto removido com sucesso"}
