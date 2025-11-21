# app/utils/security.py
from passlib.context import CryptContext
from jose import jwt
from datetime import datetime, timedelta
from app.core.config import settings

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Gera hash da senha
def hash_password(password: str) -> str:
    return pwd_context.hash(password)

# Verifica senha
def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)

# Cria token JWT
def create_token(data: dict, expires_in: int = 60):
    to_encode = data.copy()
    expire = datetime.utcnow() + timedelta(minutes=expires_in)
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, settings.JWT_SECRET, algorithm=settings.JWT_ALGORITHM)
