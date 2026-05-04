# API de Produtos

API REST para gerenciar produtos, feita com FastAPI e SQLite.

## Como rodar

Instale as dependências:

```
pip install -r requirements.txt
```

Sobe o servidor:

```
python -m uvicorn main:app --reload
```

Pra testar as rotas abre no navegador: http://localhost:8000/docs

## Rotas

- POST /produtos — cria um produto
- GET /produtos — lista todos
- GET /produtos/{id} — busca por ID
- PUT /produtos/{id} — atualiza
- DELETE /produtos/{id} — deleta
