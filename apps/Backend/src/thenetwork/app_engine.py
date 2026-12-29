from sqlalchemy import create_engine, Engine
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from thenetwork.app_config import DATABASE_URL

engine: AsyncEngine = create_async_engine(
    echo=True,
    url=DATABASE_URL
)

sync_engine: Engine = create_engine(
    DATABASE_URL,
    echo=True,
)

