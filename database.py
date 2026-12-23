#database.py
from sqlalchemy.ext.asyncio import AsyncSession,async_sessionmaker,create_async_engine  #type:ignore
from sqlalchemy.orm import DeclarativeBase  #type:ignore
from sqlalchemy import StaticPool

from dotenv import load_dotenv  #type:ignore
import os

#SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///./blog.db"
SQLALCHEMY_DATABASE_URL = "sqlite+aiosqlite:///:memory:"
# SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

# load_dotenv()  
# db_url = os.getenv("DATABASE_URL")  
    

engine = create_async_engine(
    SQLALCHEMY_DATABASE_URL,
    connect_args={"check_same_thread": False},
     poolclass=StaticPool,
)

AsyncSessionLocal = async_sessionmaker(
    engine,
    class_=AsyncSession,
    expire_on_commit=False,
)


class Base(DeclarativeBase):
    pass


async def get_db():
    async with AsyncSessionLocal() as session:
        yield session