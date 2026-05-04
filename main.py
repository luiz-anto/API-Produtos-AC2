from fastapi import FastAPI
from database.database import init_db
from routes.produto_routes import router as produto_router

app = FastAPI(
    title="API de Produtos",
    description="CRUD de produtos com FastAPI e SQLite — arquitetura em camadas",
    version="1.0.0"
)

# Inicializa o banco ao subir a aplicação
init_db()

# Registra as rotas de produtos
app.include_router(produto_router)


@app.get("/", tags=["Root"])
def root():
    return {"mensagem": "API de Produtos funcionando!"}
