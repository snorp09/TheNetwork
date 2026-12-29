from sqlalchemy import create_engine, Engine
from sqlalchemy.ext.asyncio import AsyncEngine, create_async_engine
from thenetwork.app_config import DATABASE_URL_ASYNC, DATABASE_URL_SYNC

engine: AsyncEngine = create_async_engine(
    echo=True,
    url=DATABASE_URL_ASYNC
)

sync_engine: Engine = create_engine(
    DATABASE_URL_SYNC,
    echo=True,
)
