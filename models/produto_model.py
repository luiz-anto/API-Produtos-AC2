from pydantic import BaseModel
from typing import Optional


class ProdutoCreate(BaseModel):
    """Schema usado para CRIAR um produto (POST)."""
    nome: str
    descricao: Optional[str] = None
    preco: float
    estoque: int = 0


class ProdutoUpdate(BaseModel):
    """Schema usado para ATUALIZAR um produto (PUT).
    Todos os campos são opcionais — atualiza só o que vier.
    """
    nome: Optional[str] = None
    descricao: Optional[str] = None
    preco: Optional[float] = None
    estoque: Optional[int] = None


class ProdutoResponse(BaseModel):
    """Schema de resposta que inclui o ID."""
    id: int
    nome: str
    descricao: Optional[str] = None
    preco: float
    estoque: int

    class Config:
        from_attributes = True
