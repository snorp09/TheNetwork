import os
from dotenv import load_dotenv
from sqlalchemy import URL

load_dotenv()


DATABASE_URL_ASYNC = URL.create(
    drivername="postgresql+asyncpg",
    username=os.getenv("DB_USER", "user"),
    password=os.getenv("DB_PASSWORD", "password"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME", "dbname")
)

DATABASE_URL_SYNC = URL.create(
    drivername="postgresql+psycopg2",
    username=os.getenv("DB_USER", "user"),
    password=os.getenv("DB_PASSWORD", "password"),
    host=os.getenv("DB_HOST", "localhost"),
    port=int(os.getenv("DB_PORT", "5432")),
    database=os.getenv("DB_NAME", "dbname")
)
