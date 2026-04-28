from datetime import date
from sqlalchemy.orm import Session
from app.models.loan_model import LoanModel
from app.repositories.base_repository import BaseRepository


class LoanRepository(BaseRepository[LoanModel]):
    def __init__(self, session: Session):
        super().__init__(session, LoanModel)

    def get_by_user_name(self, user_name: str) -> list[LoanModel]:
        return self.session.query(LoanModel).filter(LoanModel.user_name.ilike(f"%{user_name}%")).all()

    def get_by_book_id(self, book_id: int) -> list[LoanModel]:
        return self.session.query(LoanModel).filter(LoanModel.book_id == book_id).all()

    def get_active_loan_by_book_id(self, book_id: int) -> LoanModel | None:
        return (self.session.query(LoanModel).filter(LoanModel.book_id == book_id, LoanModel.returned == False).first())

    def get_active_loans(self) -> list[LoanModel]:
        return self.session.query(LoanModel).filter(LoanModel.returned == False).all()

    def get_returned_loans(self) -> list[LoanModel]:
        return self.session.query(LoanModel).filter(LoanModel.returned == True).all()

    def get_overdue_loans(self) -> list[LoanModel]:
        return (self.session.query(LoanModel).filter(LoanModel.returned == False, LoanModel.return_date < date.today()).all())

    