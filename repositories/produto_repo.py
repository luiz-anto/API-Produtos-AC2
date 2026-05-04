from database.database import get_connection
from typing import Optional


def criar_produto(nome: str, descricao: Optional[str],
                  preco: float, estoque: int) -> dict:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        """INSERT INTO PRODUTOS (nome, descricao, preco, estoque)
           VALUES (?, ?, ?, ?)""",
        (nome, descricao, preco, estoque)
    )
    conn.commit()
    produto_id = cursor.lastrowid
    conn.close()
    return buscar_por_id(produto_id)


def listar_produtos() -> list:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM PRODUTOS")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]


def buscar_por_id(produto_id: int) -> Optional[dict]:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM PRODUTOS WHERE id = ?", (produto_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None


def atualizar_produto(produto_id: int, campos: dict) -> Optional[dict]:
    if not campos:
        return buscar_por_id(produto_id)

    set_clause = ", ".join(f"{k} = ?" for k in campos.keys())
    valores = list(campos.values()) + [produto_id]

    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute(
        f"UPDATE PRODUTOS SET {set_clause} WHERE id = ?", valores
    )
    conn.commit()
    conn.close()
    return buscar_por_id(produto_id)


def deletar_produto(produto_id: int) -> bool:
    conn = get_connection()
    cursor = conn.cursor()
    cursor.execute("DELETE FROM PRODUTOS WHERE id = ?", (produto_id,))
    afetados = cursor.rowcount
    conn.commit()
    conn.close()
    return afetados > 0
