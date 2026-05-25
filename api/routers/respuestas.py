"""Captura de respuestas — RF-05 y RF-06 (prevención de duplicados)."""
import hashlib
from datetime import datetime, timedelta
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request, status
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..database import get_db
from ..models import Encuesta, Respuesta
from ..schemas import RespuestaCreate, RespuestaOut

router = APIRouter(prefix="/encuestas", tags=["respuestas"])

DUP_WINDOW = timedelta(hours=1)


def _device_hash(request: Request) -> str:
    """Hash salado a partir de IP + User-Agent. RNF-13: no es reversible."""
    base = f"{request.client.host if request.client else '0.0.0.0'}|{request.headers.get('user-agent', '')}"
    return hashlib.sha256(base.encode("utf-8")).hexdigest()


@router.post(
    "/{qr_token}/respuestas",
    response_model=RespuestaOut,
    status_code=status.HTTP_201_CREATED,
)
def crear_respuesta(
    qr_token: str,
    data: RespuestaCreate,
    request: Request,
    db: Annotated[Session, Depends(get_db)],
):
    enc = db.scalar(select(Encuesta).where(Encuesta.qr_token == qr_token, Encuesta.activo.is_(True)))
    if enc is None:
        raise HTTPException(status.HTTP_404_NOT_FOUND, "Encuesta no disponible")

    device = _device_hash(request)

    # RF-06: rechazar duplicado del mismo dispositivo dentro de la ventana
    desde = datetime.utcnow() - DUP_WINDOW
    duplicada = db.scalar(
        select(Respuesta).where(
            Respuesta.encuesta_id == enc.id,
            Respuesta.device_hash == device,
            Respuesta.timestamp >= desde,
        )
    )
    if duplicada is not None:
        raise HTTPException(status.HTTP_409_CONFLICT, "Ya registraste tu opinión recientemente")

    resp = Respuesta(encuesta_id=enc.id, device_hash=device, **data.model_dump())
    db.add(resp)
    db.commit()
    db.refresh(resp)
    return resp
