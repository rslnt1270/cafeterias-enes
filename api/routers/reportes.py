"""Tablero y exportación — RF-08 y RF-09 (CSV)."""
import csv
import io
from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends
from fastapi.responses import StreamingResponse
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from ..auth import audit, require_rol
from ..database import get_db
from ..models import Cafeteria, Encuesta, Menu, Respuesta, Usuario
from ..schemas import ResumenCafeteria

router = APIRouter(prefix="/reportes", tags=["reportes"])


def _query_resumen(db: Session, desde: date | None, hasta: date | None):
    avg_general = (
        (func.avg(Respuesta.sabor) + func.avg(Respuesta.porcion)
         + func.avg(Respuesta.higiene) + func.avg(Respuesta.atencion)) / 4
    )
    stmt = (
        select(
            Cafeteria.id.label("cafeteria_id"),
            Cafeteria.nombre.label("cafeteria"),
            func.count(Respuesta.id).label("respuestas"),
            avg_general.label("promedio_general"),
            func.avg(Respuesta.sabor).label("sabor"),
            func.avg(Respuesta.porcion).label("porcion"),
            func.avg(Respuesta.higiene).label("higiene"),
            func.avg(Respuesta.atencion).label("atencion"),
        )
        .join(Menu, Menu.cafeteria_id == Cafeteria.id, isouter=True)
        .join(Encuesta, Encuesta.menu_id == Menu.id, isouter=True)
        .join(Respuesta, Respuesta.encuesta_id == Encuesta.id, isouter=True)
        .group_by(Cafeteria.id, Cafeteria.nombre)
        .order_by(Cafeteria.nombre)
    )
    if desde is not None:
        stmt = stmt.where(Menu.fecha >= desde)
    if hasta is not None:
        stmt = stmt.where(Menu.fecha <= hasta)
    return db.execute(stmt).mappings().all()


@router.get("/resumen", response_model=list[ResumenCafeteria])
def resumen(
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("autoridad", "administrador"))],
    desde: date | None = None,
    hasta: date | None = None,
):
    """RF-08: tablero con promedios por cafetería en el rango indicado."""
    return list(_query_resumen(db, desde, hasta))


@router.get("/resumen.csv")
def resumen_csv(
    db: Annotated[Session, Depends(get_db)],
    user: Annotated[Usuario, Depends(require_rol("autoridad", "administrador"))],
    desde: date | None = None,
    hasta: date | None = None,
):
    """RF-09: descarga el mismo resumen en CSV."""
    filas = _query_resumen(db, desde, hasta)
    buf = io.StringIO()
    writer = csv.writer(buf)
    writer.writerow(["cafeteria_id", "cafeteria", "respuestas", "promedio_general",
                     "sabor", "porcion", "higiene", "atencion"])
    for f in filas:
        writer.writerow([
            f["cafeteria_id"], f["cafeteria"], f["respuestas"],
            round(f["promedio_general"], 2) if f["promedio_general"] is not None else "",
            round(f["sabor"], 2) if f["sabor"] is not None else "",
            round(f["porcion"], 2) if f["porcion"] is not None else "",
            round(f["higiene"], 2) if f["higiene"] is not None else "",
            round(f["atencion"], 2) if f["atencion"] is not None else "",
        ])
    buf.seek(0)
    audit(db, user.id, "descargar", "reporte:resumen.csv")
    return StreamingResponse(
        iter([buf.getvalue()]),
        media_type="text/csv",
        headers={"Content-Disposition": 'attachment; filename="resumen.csv"'},
    )
