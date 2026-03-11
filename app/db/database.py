# database.py
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, declarative_base
from dotenv import load_dotenv
import os
import asyncio

# Absolute path to .env
dotenv_path = r"C:\Users\julzd\Auth-Server\app\.env"

# --- DEBUG: print all lines in .env ---
print("DEBUG: Raw .env contents:")
try:
    with open(dotenv_path, "r", encoding="utf-8") as f:
        for i, line in enumerate(f, start=1):
            print(f"{i:02d}: {repr(line.strip())}")
except Exception as e:
    print("Error reading .env:", e)

# Load environment variables (force override)
load_dotenv(dotenv_path=dotenv_path, override=True)

# --- DEBUG: check if variables are loaded ---
print("DEBUG: Parsed environment variables:")
for var in ["DATABASE_URL", "REDIS_URL", "JWT_SECRET", "JWT_ALGORITHM"]:
    value = os.getenv(var)
    print(f"{var} = {repr(value)}")

# Read DATABASE_URL
DATABASE_URL = os.getenv("DATABASE_URL")
if DATABASE_URL is None:
    raise ValueError("DATABASE_URL not found in environment variables!")

# Create SQLAlchemy async engine
engine = create_async_engine(DATABASE_URL, echo=True)  # echo=True for debug SQL logs

# Async session factory
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Base class for ORM models
Base = declarative_base()

# FastAPI dependency
async def get_db():
    async with AsyncSessionLocal() as session:
        yield session

# --- Optional: quick test connection ---
async def test_connection():
    async with engine.connect() as conn:
        result = await conn.execute("SELECT 1")
        print("DB test query result:", await result.fetchone())

if __name__ == "__main__":
    asyncio.run(test_connection())
