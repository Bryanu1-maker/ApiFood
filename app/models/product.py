from sqlalchemy import Column, Integer, String, Float, Boolean
from app.core.database import Base


class Product(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False, index=True)
    descricao = Column(String(255), nullable=True)
    preco = Column(Float, nullable=False)
    imagem_url = Column(String(255), nullable=True)
    disponivel = Column(Boolean, default=True)
