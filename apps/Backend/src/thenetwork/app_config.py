from dotenv import load_dotenv

load_dotenv()

import os

DATABASE_URL = os.getenv("DATABASE_URL") or "postgresql+asyncpg://user:password@localhost/dbname"