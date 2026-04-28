from pydantic import BaseModel, Field
from typing import Optional

class Book(BaseModel):
    id: Optional[int] = None  # Opcional, gerado pelo banco
    title: str = Field(..., min_length=1, max_length=500)  # Título obrigatório
    isbn: Optional[str] = Field(None, min_length=10, max_length=17)  # ISBN opcional

    class Config:
        from_attributes = True

    def __str__(self):
        return f"Book: {self.title}"
    
    
    
