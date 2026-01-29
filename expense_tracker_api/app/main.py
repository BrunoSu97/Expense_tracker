#Ponto de entrar da API

from fastapi import FastAPI
from app.core.config import settings


app = FastAPI(title="Expense Tracker API", version="1.0.0") #Cria a aplicação

@app.get("/health") #	Endpoint para verificar se a API está funcionando
async def health_check():
    return {"status": "ok", "database_url": settings.DATABASE_URL}


