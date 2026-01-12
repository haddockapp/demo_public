from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

app = FastAPI()

DATABASE_URL = os.getenv(
    "DATABASE_URL", "postgresql://user:password@db:5432/appdb")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()


class Item(Base):
    __tablename__ = "items"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, index=True)


# Create tables
Base.metadata.create_all(bind=engine)

SECRET_ENV = os.getenv("MY_SECRET_ENV", "NOT_SET")
CLEAR_ENV = os.getenv("MY_CLEAR_ENV", "NOT_SET")

@app.get("/")
def list_items():
    db = SessionLocal()
    items = db.query(Item).all()
    db.close()
    return [{"id": item.id, "name": item.name} for item in items]

@app.get("/env")
def get_env():
    return {"secret": SECRET_ENV, "clear": CLEAR_ENV}
