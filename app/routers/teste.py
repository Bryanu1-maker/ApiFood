from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.core.database import SessionLocal
from app.models.teste import Teste
from app.schemas.teste import TesteResponse

router = APIRouter(prefix="/teste", tags=["Teste"])

# Função que abre e fecha conexão automaticamente
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Rota GET para listar todos os registros
@router.get("/", response_model=list[TesteResponse])
def listar_teste(db: Session = Depends(get_db)):
    dados = db.query(Teste).all()
    return dados
