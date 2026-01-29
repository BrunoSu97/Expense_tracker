# ============================================
# Configuração do Banco de Dados (Assíncrono)
# ============================================
# Este arquivo configura a conexão com o banco
# usando SQLAlchemy no modo async.
# Toda interação com o banco passa por aqui.


from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession, async_sessionmaker
from sqlalchemy.orm import declarative_base
from app.core.config import settings

# Engine: Motor que gerencia a conexão com o banco.
# Não faz queries diretamente, apenas mantém o "canal" aberto.
engine = create_async_engine(settings.DATABASE_URL) #Motor que conecta ao banco de dados


# SessionLocal: Fábrica de sessões.
# Cada sessão é como uma "conversa" temporária com o banco.
# - bind=engine: conecta a sessão ao motor acima
# - class_=AsyncSession: usa sessões assíncronas
# - expire_on_commit=False: mantém os dados acessíveis após salvar
AsyncSessionLocal = async_sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)  # Fábrica que cria sessões para fazer queries


# Base: Classe mãe de todos os modelos (tabelas).
# Toda tabela do banco vai herdar desta classe.
# Ex: class User(Base): ...
Base = declarative_base() #Classe base para criar modelos/tabelas

# get_db: Dependência do FastAPI.
# Cria uma sessão no início da requisição
# e fecha automaticamente no final.
# Usada assim nas rotas: def rota(db: Session = Depends(get_db))
async def get_db():  #Dependência que fornece uma sessão para cada requisição
    async with AsyncSessionLocal() as session:
        yield session


