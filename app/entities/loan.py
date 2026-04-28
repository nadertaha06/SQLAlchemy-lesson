from pydantic import BaseModel, Field, model_validator
from typing import Optional
from datetime import date
class Loan(BaseModel):
    id: Optional[int] = None  # Opcional, gerado pelo banco
    book_id: int = Field(..., ge=1)
    user_name: str = Field(...,min_length=1,max_length=255)
    loan_date: date
    return_date: Optional[date] = None
    returned: bool = False
    
    @model_validator(mode="after")
    def validar_consistencia(self):
        if self.returned and self.return_date is None:
            raise ValueError("Se returned=True, return_date deve existir")

        if not self.returned and self.return_date is not None:
            raise ValueError("Se return_date existe, returned deve ser True")

        return self

    class Config:
        from_attributes = True

    def __str__(self):
        return f"Loan: ID:{self.id},book_id:{self.book_id},user_name:{self.user_name},loan_date:{self.loan_date},return_date:{self.return_date},returned:{self.returned}"
    
    
    
