# SQLAlchemy Lesson

Projeto didático de uma biblioteca utilizando **SQLAlchemy 2.0** com padrão Repository, migrations via **Alembic** e validação com **Pydantic**.

## Domínio

O projeto modela um sistema de biblioteca com três entidades principais:

- **Author** — autores com nome e e-mail
- **Book** — livros com título e ISBN (relacionamento many-to-many com autores)
- **Loan** — empréstimos de livros a usuários com controle de datas e devolução

## Estrutura

```
app/
├── database/       # Configuração do engine e sessão
├── models/         # Modelos SQLAlchemy (mapeamento ORM)
├── entities/       # Entidades Pydantic (validação)
├── repositories/   # Camada de acesso a dados
└── alembic/        # Migrations do banco de dados

examples/           # Scripts de exemplo de uso
```

## Requisitos

- Python 3.10+
- MySQL (ou outro banco compatível)

## Instalação

```bash
# Criar e ativar ambiente virtual
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Instalar dependências
pip install -r requirements.txt
```

## Configuração

Copie o arquivo de exemplo e preencha com suas credenciais:

```bash
cp env.example .env
```

Edite o `.env`:

```env
DATABASE_URL=mysql+pymysql://usuario:senha@localhost/nome_do_banco
```

## Migrations

```bash
# Aplicar todas as migrations
alembic upgrade head

# Criar uma nova migration
alembic revision --autogenerate -m "descrição"

# Reverter a última migration
alembic downgrade -1
```

> Execute os comandos Alembic a partir da pasta `app/`.

## Exemplos

```bash
# Exemplo básico: criar autores e livros
python examples/basic_example.py

# Exemplo de autores
python examples/author_example.py

# Exemplo de empréstimos
python examples/loan_example.py

# Exemplo avançado
python examples/advanced_example.py
```

## Dependências principais

| Pacote | Versão | Descrição |
|---|---|---|
| SQLAlchemy | 2.0.30 | ORM principal |
| Alembic | 1.13.1 | Migrations |
| Pydantic | 2.7.1 | Validação de entidades |
| PyMySQL | 1.1.2 | Driver MySQL |
| psycopg2-binary | 2.9.9 | Driver PostgreSQL |
| python-dotenv | 1.0.1 | Variáveis de ambiente |
