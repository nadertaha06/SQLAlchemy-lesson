from pydantic import BaseModel, EmailStr, Field
from typing import Optional

class Author(BaseModel):
    """
    Entidade Author - Representa um autor de livros

    Esta é nossa representação 'pura' de um autor,
    independente de como ele é armazenado no banco
    """
    id: Optional[int] = None  # Opcional pois é gerado pelo banco
    name: str = Field(..., min_length=1, max_length=255)
    email: EmailStr

    class Config:
        # Permite converter objetos SQLAlchemy para Pydantic
        from_attributes = True

    def __str__(self):
        return f"Author: {self.name} ({self.email})"