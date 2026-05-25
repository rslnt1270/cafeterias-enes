"""Encuestas y generación de QR — RF-03 y RF-04 (acceso público al formulario)."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.responses import Response
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import require_rol
from ..database import get_db
from ..models import Encuesta, Usuario
from ..qr import render_png, survey_url
from ..schemas import EncuestaOut, EncuestaPublica

router = APIRouter(tags=["encuestas"])


@router.get("/encuestas/", response_model=list[EncuestaOut])
def listar(
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("autoridad", "administrador"))],
):
    return db.scalars(select(Encuesta).order_by(Encuesta.fecha_emision.desc())).all()


@router.get(
    "/encuestas/{encuesta_id}/qr.png",
    responses={200: {"content": {"image/png": {}}}},
)
def descargar_qr(
    encuesta_id: int,
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("autoridad", "administrador"))],
):
    """RF-03: devuelve la imagen PNG del QR de la encuesta."""
    enc = db.get(Encuesta, encuesta_id)
    if enc is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Encuesta no encontrada")
    png = render_png(survey_url(enc.qr_token))
    return Response(content=png, media_type="image/png")


@router.get("/r/{qr_token}", response_model=EncuestaPublica)
def abrir_publico(qr_token: str, db: Annotated[Session, Depends(get_db)]):
    """RF-04: endpoint público al que apunta el QR. No requiere login.

    Devuelve los datos mínimos para que la PWA renderice el formulario.
    """
    enc = db.scalar(select(Encuesta).where(Encuesta.qr_token == qr_token, Encuesta.activo.is_(True)))
    if enc is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Encuesta no disponible")
    menu = enc.menu
    return EncuestaPublica(
        encuesta_id=enc.id,
        cafeteria=menu.cafeteria.nombre,
        fecha_menu=menu.fecha,
        descripcion_menu=menu.descripcion,
    )
