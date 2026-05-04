from fastapi import FastAPI
from database.database import init_db
from routes.produto_routes import router as produto_router

app = FastAPI(
    title="API de Produtos",
    description="CRUD de produtos com FastAPI e SQLite — arquitetura em camadas",
    version="1.0.0"
)


init_db()

app.include_router(produto_router)


@app.get("/", tags=["Root"])
def root():
    return {"mensagem": "API de Produtos funcionando!"}
