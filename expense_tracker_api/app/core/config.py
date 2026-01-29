#Configurações gerais do sistema

#Centralização de todas as configurações do sistema...

#BaseSettings: Permite sobrescrever valores via variáveis de ambiente (útil para produção).

from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "sqlite+aiosqlite:///./expenses.db" #Endereço do banco de dados
    SECRET_KEY: str = "09d25e094faa6ca2556c818166b7a9563b93f7099f6f0f4caa6cf63b88e8d3e7"  #Chave para assinar tokens JWT (autenticação)
    ALGORITHM: str = "HS256"  #	Algoritmo de criptografia do JWT
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30 #Tempo até o token expirar

settings = Settings()
