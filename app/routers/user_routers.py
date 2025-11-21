from typing import List

from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session

from app.core.database import get_db
from app.models.user import User
from app.schemas.user import UserCreate, UserResponse
from app.utils.security import hash_password, verify_password, create_token

router = APIRouter(prefix="/usuarios", tags=["Usuarios"])


# ---------- MODELOS AUXILIARES ----------

class UsuarioLogin(BaseModel):
    email: EmailStr
    password: str


# ---------- ENDPOINTS ----------

@router.post("/registrar", response_model=UserResponse)
def registrar_usuario(usuario: UserCreate, db: Session = Depends(get_db)):
    """Cria um novo usuário."""
    existente = db.query(User).filter(User.email == usuario.email).first()
    if existente:
        raise HTTPException(status_code=400, detail="Email já cadastrado")

    novo = User(
        name=usuario.name,
        email=usuario.email,
        password=hash_password(usuario.password),
    )
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo


@router.post("/login")
def login_usuario(dados: UsuarioLogin, db: Session = Depends(get_db)):
    """Login do usuário, devolve token JWT."""
    user = db.query(User).filter(User.email == dados.email).first()

    if not user or not verify_password(dados.password, user.password):
        raise HTTPException(status_code=401, detail="Credenciais inválidas")

    token = create_token({"sub": user.email})
    return {"access_token": token}


@router.get("/", response_model=List[UserResponse])
def listar_usuarios(db: Session = Depends(get_db)):
    """Lista todos os usuários."""
    return db.query(User).all()


@router.delete("/{id_usuario}")
def deletar_usuario(id_usuario: int, db: Session = Depends(get_db)):
    """Remove um usuário pelo ID."""
    user = db.query(User).filter(User.id == id_usuario).first()
    if not user:
        raise HTTPException(status_code=404, detail="Usuário não encontrado")

    db.delete(user)
    db.commit()
    return {"detail": "Usuário deletado com sucesso"}
