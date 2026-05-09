from fastapi import FastAPI
from database.db import engine, Base
from routers import owners, pets, appointments # Importarás estos routers

# Crear tablas (si no usas Alembic directamente)
Base.metadata.create_all(bind=engine)

app = FastAPI(title="VetAI - Gestión Veterinaria Inteligente")

# Aquí incluirías los routers:
# app.include_router(owners.router)
# app.include_router(pets.router)

@app.get("/")
def home():
    return {"message": "Bienvenido a VetAI API"}