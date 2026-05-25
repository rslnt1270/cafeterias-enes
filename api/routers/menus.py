"""Registro del menú diario — RF-02. Al crear un menú se emite su Encuesta automáticamente."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import audit, require_rol
from ..database import get_db
from ..models import Cafeteria, Encuesta, Menu, Usuario
from ..qr import new_token
from ..schemas import MenuCreate, MenuOut

router = APIRouter(prefix="/menus", tags=["menus"])


@router.get("/", response_model=list[MenuOut])
def listar(
    db: Annotated[Session, Depends(get_db)],
    cafeteria_id: int | None = None,
):
    stmt = select(Menu)
    if cafeteria_id is not None:
        stmt = stmt.where(Menu.cafeteria_id == cafeteria_id)
    return db.scalars(stmt.order_by(Menu.fecha.desc())).all()


@router.post(
    "/",
    response_model=MenuOut,
    status_code=status.HTTP_201_CREATED,
)
def crear(
    data: MenuCreate,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("administrador"))],
):
    cafe = db.get(Cafeteria, data.cafeteria_id)
    if cafe is None or not cafe.activo:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Cafetería no encontrada o inactiva")

    # Evitar menú duplicado (cafetería + fecha)
    existente = db.scalar(
        select(Menu).where(Menu.cafeteria_id == data.cafeteria_id, Menu.fecha == data.fecha)
    )
    if existente is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, "Ya existe menú para esa cafetería y fecha")

    menu = Menu(**data.model_dump())
    db.add(menu)
    db.flush()  # asignar id antes de crear la Encuesta

    # Emisión automática de la Encuesta asociada
    encuesta = Encuesta(menu_id=menu.id, qr_token=new_token())
    db.add(encuesta)

    db.commit()
    db.refresh(menu)
    audit(db, user.id, "crear", f"menu:{menu.id}")
    return menu
