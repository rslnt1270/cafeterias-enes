"""Autenticación JWT mínima (RF-07). Hash de contraseñas con bcrypt (RNF-04)."""
import os
from datetime import datetime, timedelta
from typing import Annotated

import bcrypt
from fastapi import Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer
from jose import JWTError, jwt
from sqlalchemy import select
from sqlalchemy.orm import Session

from .database import get_db
from .models import Usuario

JWT_SECRET = os.getenv("JWT_SECRET", "cambia-este-secreto-en-produccion")
JWT_ALG = "HS256"
JWT_EXP_HOURS = int(os.getenv("JWT_EXP_HOURS", "8"))

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")


def hash_password(plain: str) -> str:
    return bcrypt.hashpw(plain.encode("utf-8"), bcrypt.gensalt()).decode("utf-8")


def verify_password(plain: str, hashed: str) -> bool:
    try:
        return bcrypt.checkpw(plain.encode("utf-8"), hashed.encode("utf-8"))
    except ValueError:
        return False


def create_access_token(subject: str, rol: str) -> str:
    payload = {
        "sub": subject,
        "rol": rol,
        "exp": datetime.utcnow() + timedelta(hours=JWT_EXP_HOURS),
    }
    return jwt.encode(payload, JWT_SECRET, algorithm=JWT_ALG)


def get_current_user(
    token: Annotated[str, Depends(oauth2_scheme)],
    db: Annotated[Session, Depends(get_db)],
) -> Usuario:
    cred_exc = HTTPException(status.HTTP_401_UNAUTHORIZED, "Credenciales inválidas")
    try:
        payload = jwt.decode(token, JWT_SECRET, algorithms=[JWT_ALG])
        email: str | None = payload.get("sub")
        if email is None:
            raise cred_exc
    except JWTError:
        raise cred_exc
    user = db.scalar(select(Usuario).where(Usuario.email == email))
    if user is None:
        raise cred_exc
    return user


def require_rol(*roles_permitidos: str):
    """Dependencia que restringe el endpoint a ciertos roles."""

    def _checker(user: Annotated[Usuario, Depends(get_current_user)]) -> Usuario:
        if user.rol not in roles_permitidos:
            raise HTTPException(status.HTTP_403_FORBIDDEN, "Rol no autorizado")
        return user

    return _checker


def audit(db: Session, usuario_id: int | None, accion: str, recurso: str) -> None:
    """RF-11: registra una acción administrativa en la bitácora."""
    from .models import Auditoria

    db.add(Auditoria(usuario_id=usuario_id, accion=accion, recurso=recurso))
    db.commit()
