import sys
from pathlib import Path
from datetime import date, timedelta

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database.database import SessionLocal, Base, engine
from app.models.book_model import BookModel
from app.models.loan_model import LoanModel
from app.repositories.book_repository import BookRepository
from app.repositories.loan_repository import LoanRepository


def main():
    session = SessionLocal()

    try:
        loan_repo = LoanRepository(session)
        book_repo = BookRepository(session)

        # Limpar dados existentes respeitando a ordem das foreign keys
        author_book_association = Base.metadata.tables["author_book_association"]
        session.query(LoanModel).delete()
        session.execute(author_book_association.delete())
        session.query(BookModel).delete()
        session.commit()

        # ── Criar livros ──────────────────────────────────────────────
        book1 = book_repo.add(BookModel(title="Dom Casmurro", isbn="978-8525406958"))
        book2 = book_repo.add(BookModel(title="O Cortiço", isbn="978-8572328296"))
        book3 = book_repo.add(BookModel(title="Memórias Póstumas", isbn="978-8535910663"))
        print(f"Livros cadastrados: {book1.title}, {book2.title}, {book3.title}\n")

        # ── Criar empréstimos ─────────────────────────────────────────
        hoje = date.today()

        loan1 = loan_repo.add(LoanModel(
            book_id=book1.id,
            user_name="Ana Lima",
            loan_date=hoje,
            return_date=hoje + timedelta(days=14),
            returned=False,
        ))

        loan2 = loan_repo.add(LoanModel(
            book_id=book2.id,
            user_name="Carlos Souza",
            loan_date=hoje - timedelta(days=20),
            return_date=hoje - timedelta(days=6),  # ← vencido há 6 dias
            returned=False,
        ))

        loan3 = loan_repo.add(LoanModel(
            book_id=book3.id,
            user_name="Ana Lima",
            loan_date=hoje - timedelta(days=30),
            return_date=hoje - timedelta(days=16),
            returned=True,  # ← já devolvido
        ))

        print("============= Todos os Empréstimos =============")
        for loan in loan_repo.get_all():
            print(loan)
        print()

        # ── Busca por nome ────────────────────────────────────────────
        print("============= Empréstimos de 'Ana' =============")
        for loan in loan_repo.get_by_user_name("Ana"):
            print(f"  Livro ID {loan.book_id} | devolvido: {loan.returned}")
        print()

        # ── Histórico completo de um livro ────────────────────────────
        print(f"============= Histórico do livro '{book3.title}' =============")
        for loan in loan_repo.get_by_book_id(book3.id):
            print(f"  Usuário: {loan.user_name} | devolvido: {loan.returned}")
        print()

        # ── Empréstimo ativo de um livro específico ───────────────────
        print(f"============= Empréstimo ativo de '{book1.title}' =============")
        active = loan_repo.get_active_loan_by_book_id(book1.id)
        if active:
            print(f"  Em posse de: {active.user_name} | devolução: {active.return_date}")
        else:
            print("  Livro disponível")
        print()

        # ── Todos os empréstimos ativos ───────────────────────────────
        print("============= Empréstimos Ativos =============")
        for loan in loan_repo.get_active_loans():
            print(f"  {loan.user_name} → livro ID {loan.book_id} | devolução: {loan.return_date}")
        print()

        # ── Empréstimos já devolvidos ─────────────────────────────────
        print("============= Empréstimos Devolvidos =============")
        for loan in loan_repo.get_returned_loans():
            print(f"  {loan.user_name} → livro ID {loan.book_id}")
        print()

        # ── Empréstimos em atraso ─────────────────────────────────────
        print("============= Empréstimos em Atraso =============")
        overdue = loan_repo.get_overdue_loans()
        if overdue:
            for loan in overdue:
                dias = (hoje - loan.return_date).days
                print(f"  {loan.user_name} → livro ID {loan.book_id} | {dias} dia(s) de atraso")
        else:
            print("  Nenhum empréstimo em atraso")
        print()

        # ── Devolver um livro ─────────────────────────────────────────
        print("============= Devolvendo 'Dom Casmurro' =============")
        loan1.returned = True
        loan1.return_date = hoje
        loan_repo.update(loan1)
        active_after = loan_repo.get_active_loan_by_book_id(book1.id)
        print(f"  Livro disponível agora: {active_after is None}")

    finally:
        session.close()


if __name__ == "__main__":
    main()
