from fastapi import HTTPException
from models.produto_model import ProdutoCreate, ProdutoUpdate
import repositories.produto_repo as repo


def criar_produto(dados: ProdutoCreate) -> dict:
    if dados.preco < 0:
        raise HTTPException(
            status_code=422,
            detail="O preço do produto não pode ser negativo."
        )
    if dados.estoque < 0:
        raise HTTPException(
            status_code=422,
            detail="O estoque não pode ser negativo."
        )
    return repo.criar_produto(
        nome=dados.nome,
        descricao=dados.descricao,
        preco=dados.preco,
        estoque=dados.estoque
    )


def listar_produtos() -> list:
    return repo.listar_produtos()


def buscar_por_id(produto_id: int) -> dict:
    produto = repo.buscar_por_id(produto_id)
    if not produto:
        raise HTTPException(
            status_code=404,
            detail=f"Produto com ID {produto_id} não encontrado."
        )
    return produto


def atualizar_produto(produto_id: int, dados: ProdutoUpdate) -> dict:
    buscar_por_id(produto_id)  # garante que existe (404 se não)

    if dados.preco is not None and dados.preco < 0:
        raise HTTPException(
            status_code=422,
            detail="O preço não pode ser negativo."
        )
    if dados.estoque is not None and dados.estoque < 0:
        raise HTTPException(
            status_code=422,
            detail="O estoque não pode ser negativo."
        )

    campos = {k: v for k, v in dados.model_dump().items() if v is not None}
    return repo.atualizar_produto(produto_id, campos)


def deletar_produto(produto_id: int) -> dict:
    buscar_por_id(produto_id)  # 404 se não existir
    repo.deletar_produto(produto_id)
    return {"mensagem": f"Produto {produto_id} deletado com sucesso."}
