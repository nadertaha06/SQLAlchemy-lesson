from sqlalchemy import Column, Integer, String, ForeignKey,Date,Boolean
from sqlalchemy.orm import relationship
from app.database.database import Base


class LoanModel(Base):
    __tablename__ = "loans"
    
    id = Column(Integer, primary_key=True, index=True)
    book_id = Column(Integer, ForeignKey("books.id"), nullable=False, index=True)
    user_name = Column(String(255), nullable=False, index=True)
    loan_date = Column(Date, nullable=False, index=True)
    return_date = Column(Date, nullable=True, index=True)
    returned = Column(Boolean, default=False, nullable=False, index=True)
    
    book = relationship("BookModel",back_populates="loans")
    
    def __repr__(self):
        return f"<Loan(id={self.id}, book_id={self.book_id}, user_name={self.user_name}, loan_date={self.loan_date}, return_date={self.return_date}, returned={self.returned})>"
    
    