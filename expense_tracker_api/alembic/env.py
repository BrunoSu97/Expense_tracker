# ============================================
# Configuração do Alembic (Migrações)
# ============================================
# Este arquivo diz ao Alembic COMO se conectar
# ao banco e ONDE encontrar os modelos.


from logging.config import fileConfig
from sqlalchemy import engine_from_config
from sqlalchemy import pool
from alembic import context
import asyncio
import sys
import os
from app.database import Base
from sqlalchemy.ext.asyncio import async_engine_from_config


# Adiciona a pasta raiz do projeto ao path do Python.
# Sem isso, o Alembic não consegue importar a pasta "app".
sys.path.insert(0, os.path.dirname(os.path.dirname(__file__))) 


# Carrega as configurações do arquivo alembic.ini
config = context.config

# Configura o sistema de logs (mensagens no terminal)
if config.config_file_name is not None:
    fileConfig(config.config_file_name)

# target_metadata: Diz ao Alembic quais tabelas existem.
# O Alembic compara isso com o banco real para saber
# o que precisa criar/alterar/remover.
target_metadata = Base.metadata #Isso permite o Alembic comparar seus modelos com o banco e gerar migrações automáticas.



# ---- Modo Offline ----
# Gera o SQL sem conectar ao banco.
# Usado para revisar o SQL antes de executar.
def run_migrations_offline() -> None:
    """Run migrations in 'offline' mode.

    This configures the context with just a URL
    and not an Engine, though an Engine is acceptable
    here as well.  By skipping the Engine creation
    we don't even need a DBAPI to be available.

    Calls to context.execute() here emit the given string to the
    script output.

    """
    url = config.get_main_option("sqlalchemy.url")
    context.configure(
        url=url,
        target_metadata=target_metadata,
        literal_binds=True,
        dialect_opts={"paramstyle": "named"},
    )

    with context.begin_transaction():
        context.run_migrations()

# ---- Modo Online (Async) ----
# Conecta ao banco e executa as migrações.
# Como usamos async, precisamos de 3 funções:

# 1. Ponto de entrada: inicia o loop async
def run_migrations_online():
    asyncio.run(run_async_migrations())

# 2. Cria a conexão async e chama a migração
async def run_async_migrations():
    connectable = async_engine_from_config(
        config.get_section(config.config_ini_section),
        prefix="sqlalchemy.",
    )

    async with connectable.connect() as connection:
        await connection.run_sync(do_run_migrations)

    await connectable.dispose()

# 3. Executa a migração de fato (modo síncrono dentro do async)
def do_run_migrations(connection):
    context.configure(
        connection=connection,
        target_metadata=target_metadata,
    )

    with context.begin_transaction():
        context.run_migrations()


# Decide qual modo usar (offline ou online)
if context.is_offline_mode():
    run_migrations_offline()
else:
    run_migrations_online()
