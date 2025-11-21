from pydantic import BaseModel

# Schema (usado no retorno da API)
class TesteResponse(BaseModel):
    id: int
    nome: str

    class Config:
        orm_mode = True  # Permite converter diretamente objetos SQLAlchemy
