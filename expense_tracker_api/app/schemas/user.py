#UserCreate → o que usuário ENVIA (email, senha, nome)
#UserRead   → o que API DEVOLVE (sem senha!)
#UserUpdate → o que usuário pode alterar depois


from pydantic import BaseModel, EmailStr
from typing import Optional
from datetime import datetime

class UserCreate(BaseModel):
    email: EmailStr
    full_name: str
    password: str  # vamos criptografar depois


class UserRead(BaseModel):
    id: int
    is_active: bool
    created_at: datetime

    class Config:
        from_attributes = True

# Dados para atualizar perfil
class UserUpdate(BaseModel):
    full_name: Optional[str] = None
    is_active: Optional[bool] = None