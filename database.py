#database.py
from sqlalchemy import create_engine 
from sqlalchemy.orm import DeclarativeBase, sessionmaker 
from dotenv import load_dotenv
import os

# SQLALCHEMY_DATABASE_URL = "sqlite:///./blog.db"
# SQLALCHEMY_DATABASE_URL = "sqlite:///:memory:"

load_dotenv()  
db_url = os.getenv("DATABASE_URL")  


engine = create_engine(db_url, connect_args={"check_same_thread": False})

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)


class Base(DeclarativeBase):
    pass


def get_db():
    with SessionLocal() as db:
        yield db