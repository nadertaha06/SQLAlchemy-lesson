from sqlalchemy import Column, Integer, String, Table, ForeignKey
from sqlalchemy.orm import relationship
from app.database.database import Base




class BookModel(Base):
    __tablename__ = "books"
    
    
    id = Column(Integer, primary_key=True, index=True)  
    title = Column(String(255), index=True)
    isbn = Column(String(20), index=True)    
    
    authors = relationship(
        "AuthorModel",
        secondary="author_book_association",
        back_populates="books"
    )
    loans = relationship("LoanModel", back_populates="book")
    
    def __repr__(self):
        return f"<BookModel(id={self.id}, title='{self.title}', isbn='{self.isbn}')>"
    
    
    
    
    
    
    
     