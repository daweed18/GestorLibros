from fastapi import FastAPI
from backend.routers import books
from backend.database import Base, engine

# Crea las tablas en SQL Server (si no existen)
Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(books.router)
