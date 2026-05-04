from fastapi import APIRouter
from models.produto_model import ProdutoCreate, ProdutoUpdate, ProdutoResponse
import services.produto_service as service

router = APIRouter(
    prefix="/produtos",
    tags=["Produtos"]
)


@router.post("", response_model=ProdutoResponse, status_code=201)
def criar_produto(dados: ProdutoCreate):
    """Cria um novo produto."""
    return service.criar_produto(dados)


@router.get("", response_model=list[ProdutoResponse])
def listar_produtos():
    """Lista todos os produtos cadastrados."""
    return service.listar_produtos()


@router.get("/{produto_id}", response_model=ProdutoResponse)
def buscar_produto(produto_id: int):
    """Busca um produto pelo ID."""
    return service.buscar_por_id(produto_id)


@router.put("/{produto_id}", response_model=ProdutoResponse)
def atualizar_produto(produto_id: int, dados: ProdutoUpdate):
    """Atualiza parcialmente ou totalmente um produto."""
    return service.atualizar_produto(produto_id, dados)


@router.delete("/{produto_id}")
def deletar_produto(produto_id: int):
    """Remove um produto pelo ID."""
    return service.deletar_produto(produto_id)
