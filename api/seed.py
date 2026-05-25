"""Carga inicial: 6 cafeterías + un usuario administrador.

Uso:
    python -m api.seed
"""
from sqlalchemy import select

from .auth import hash_password
from .database import Base, SessionLocal, engine
from .models import Cafeteria, Usuario

CAFETERIAS = ["Aithana", "Fresno", "Azul y Oro", "CSAM", "Kiosko 1", "Kiosko 2"]

ADMIN_EMAIL = "admin@enes.local"
ADMIN_PASSWORD = "Admin123!"  # cambiar tras el primer login


def run() -> None:
    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        for nombre in CAFETERIAS:
            if not db.scalar(select(Cafeteria).where(Cafeteria.nombre == nombre)):
                db.add(Cafeteria(nombre=nombre, activo=True))
        if not db.scalar(select(Usuario).where(Usuario.email == ADMIN_EMAIL)):
            db.add(
                Usuario(
                    nombre="Administrador inicial",
                    email=ADMIN_EMAIL,
                    password_hash=hash_password(ADMIN_PASSWORD),
                    rol="administrador",
                )
            )
        db.commit()
    print(f"Seed completo · admin: {ADMIN_EMAIL} / {ADMIN_PASSWORD}")


if __name__ == "__main__":
    run()
