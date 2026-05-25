"""Gestión del catálogo de cafeterías — RF-01."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import audit, require_rol
from ..database import get_db
from ..models import Cafeteria, Usuario
from ..schemas import CafeteriaCreate, CafeteriaOut

router = APIRouter(prefix="/cafeterias", tags=["cafeterias"])


@router.get("/", response_model=list[CafeteriaOut])
def listar(db: Annotated[Session, Depends(get_db)], solo_activas: bool = False):
    stmt = select(Cafeteria)
    if solo_activas:
        stmt = stmt.where(Cafeteria.activo.is_(True))
    return db.scalars(stmt.order_by(Cafeteria.nombre)).all()


@router.post("/", response_model=CafeteriaOut, status_code=status.HTTP_201_CREATED)
def crear(
    data: CafeteriaCreate,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("administrador"))],
):
    if db.scalar(select(Cafeteria).where(Cafeteria.nombre == data.nombre)):
        raise HTTPException(status.HTTP_409_CONFLICT, "Nombre ya registrado")
    c = Cafeteria(**data.model_dump())
    db.add(c)
    db.commit()
    db.refresh(c)
    audit(db, user.id, "crear", f"cafeteria:{c.id}")
    return c


@router.put("/{cafeteria_id}", response_model=CafeteriaOut)
def actualizar(
    cafeteria_id: int,
    data: CafeteriaCreate,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("administrador"))],
):
    c = db.get(Cafeteria, cafeteria_id)
    if c is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Cafetería no encontrada")
    for k, v in data.model_dump().items():
        setattr(c, k, v)
    db.commit()
    db.refresh(c)
    audit(db, user.id, "actualizar", f"cafeteria:{c.id}")
    return c


@router.delete("/{cafeteria_id}", status_code=status.HTTP_204_NO_CONTENT)
def desactivar(
    cafeteria_id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("administrador"))],
):
    """Soft delete: marca la cafetería como inactiva."""
    c = db.get(Cafeteria, cafeteria_id)
    if c is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Cafetería no encontrada")
    c.activo = False
    db.commit()
    audit(db, user.id, "desactivar", f"cafeteria:{c.id}")
