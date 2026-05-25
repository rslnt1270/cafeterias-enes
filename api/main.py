"""Punto de entrada de la API. Crea las tablas al arrancar y monta los routers."""
from fastapi import FastAPI

from .database import Base, engine
from .routers import auth, cafeterias, encuestas, menus, reportes, respuestas

app = FastAPI(
    title="Sistema de Gestión de Cafeterías ENES Morelia",
    description=(
        "API REST que captura la satisfacción del alumnado sobre el menú diario "
        "de las cafeterías del campus (ENES Morelia, UNAM). Proyecto final del "
        "curso de Administración de Proyectos."
    ),
    version="0.1.0",
)

# Crear tablas si no existen (suficiente para el prototipo escolar; en producción se usaría Alembic).
Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(cafeterias.router)
app.include_router(menus.router)
app.include_router(encuestas.router)
app.include_router(respuestas.router)
app.include_router(reportes.router)


@app.get("/", tags=["meta"])
def root():
    return {"app": "cafeterias-enes", "docs": "/docs"}
