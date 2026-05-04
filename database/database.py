import sqlite3

DB_PATH = "produtos.db"


def get_connection():
    """Abre e retorna uma conexão com o banco SQLite."""
    conn = sqlite3.connect(DB_PATH)
    conn.row_factory = sqlite3.Row  # acesso por nome de coluna
    return conn


def init_db():
    """Cria a tabela PRODUTOS caso não exista."""
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS PRODUTOS (
            id        INTEGER PRIMARY KEY AUTOINCREMENT,
            nome      TEXT    NOT NULL,
            descricao TEXT,
            preco     REAL    NOT NULL,
            estoque   INTEGER NOT NULL DEFAULT 0
        )
    """)
    conn.commit()
    conn.close()
    print("Banco de dados inicializado com sucesso!")
