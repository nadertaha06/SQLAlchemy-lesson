import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from app.database.database import SessionLocal, Base
from app.models.author_model import AuthorModel
from app.models.book_model import BookModel
from app.repositories.author_repository import AuthorRepository
from app.repositories.book_repository import BookRepository

def main():
    session = SessionLocal()

    try:
        author_repo = AuthorRepository(session)
        book_repo = BookRepository(session)
        author_book_association = Base.metadata.tables.get("author_book_association")

        # Limpar dados existentes
        session.execute(author_book_association.delete())
        session.query(BookModel).delete()
        session.query(AuthorModel).delete()
        session.commit()

        # --- Criar autores ---
        autores_data = [
            ("Machado de Assis",  "machado@email.com"),
            ("Clarice Lispector", "clarice@email.com"),
            ("José Saramago",     "saramago@email.com"),
            ("Jorge Amado",       "jorge@email.com"),
            ("Graciliano Ramos",  "graciliano@email.com"),
        ]

        autores = []
        for nome, email in autores_data:
            autor = author_repo.add(AuthorModel(name=nome, email=email))
            autores.append(autor)
            print(f"Autor criado: {autor}")

        machado, clarice, saramago, jorge, graciliano = autores

        # --- Criar livros ---
        livros_data = [
            ("Dom Casmurro",              "978-8525406958"),
            ("A Hora da Estrela",         "978-8532511010"),
            ("Ensaio sobre a Cegueira",   "978-8535909654"),
            ("Gabriela, Cravo e Canela",  "978-8535909999"),
            ("Vidas Secas",               "978-8535910001"),
            ("Memórias Póstumas",         "978-8525406965"),
        ]

        livros = []
        for titulo, isbn in livros_data:
            livro = book_repo.add(BookModel(title=titulo, isbn=isbn))
            livros.append(livro)
            print(f"Livro criado: {livro}")

        dom_casmurro, hora_estrela, ensaio, gabriela, vidas_secas, memorias = livros

        dom_casmurro.authors.append(machado)
        memorias.authors.append(machado)

        hora_estrela.authors.append(clarice)

        ensaio.authors.append(saramago)

        gabriela.authors.append(jorge)

        vidas_secas.authors.append(graciliano)

        dom_casmurro.authors.append(clarice)

        session.commit()
        print("\n--- Relacionamentos criados ---")

        # --- Consultas ---
        print("\n--- Livros por autor ---")
        for autor in author_repo.get_authors_with_books():
            titulos = [l.title for l in autor.books]
            print(f"  {autor.name}: {titulos}")

        print("\n--- Autores por livro ---")
        for livro in book_repo.get_books_with_authors():
            nomes = [a.name for a in livro.authors]
            print(f"  {livro.title}: {nomes}")

        print("\n--- Busca por email ---")
        encontrado = author_repo.get_by_email("machado@email.com")
        print(f"  {encontrado.name} escreveu: {[l.title for l in encontrado.books]}")

        print("\n--- Busca por título parcial ---")
        resultados = book_repo.get_by_title("Dom")
        print(f"  Resultados para 'Dom': {[l.title for l in resultados]}")
        
        # --- Update ---
        clarice = author_repo.get_by_email("clarice@email.com")
        update = AuthorModel(name=clarice.name, email="clarice@gmail.com")
        clarice.email = update.email
        update_clarice = author_repo.update(clarice)
        print(f"Email atualizado: {update_clarice.email}")
        
        book_delete = book_repo.get_by_isbn("978-8535910001")
        if book_delete:
            book_repo.delete(book_delete.id)
            print(f"Livro '{book_delete.title}' removido")

    finally:
        session.close()

if __name__ == "__main__":
    main()
