from sqlalchemy import Column, Integer, String
from app.core.database import Base

# Define a tabela 'teste' no banco
class Teste(Base):
    __tablename__ = "teste"

    id = Column(Integer, primary_key=True, index=True)
    nome = Column(String(100), nullable=False)
