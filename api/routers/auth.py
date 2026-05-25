"""Autenticación — RF-07."""
from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy import select
from sqlalchemy.orm import Session

from ..auth import (
    create_access_token,
    get_current_user,
    hash_password,
    require_rol,
    verify_password,
)
from ..database import get_db
from ..models import Usuario
from ..schemas import Token, UsuarioCreate, UsuarioOut

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=Token)
def login(
    form: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Annotated[Session, Depends(get_db)],
):
    user = db.scalar(select(Usuario).where(Usuario.email == form.username))
    if user is None or not verify_password(form.password, user.password_hash):
        raise HTTPException(status.HTTP_401_UNAUTHORIZED, "Credenciales inválidas")
    token = create_access_token(subject=user.email, rol=user.rol)
    return Token(access_token=token)


@router.post("/usuarios", response_model=UsuarioOut, status_code=status.HTTP_201_CREATED)
def crear_usuario(
    data: UsuarioCreate,
    db: Annotated[Session, Depends(get_db)],
    _admin: Annotated[Usuario, Depends(require_rol("administrador"))],
):
    if db.scalar(select(Usuario).where(Usuario.email == data.email)):
        raise HTTPException(status.HTTP_409_CONFLICT, "Email ya registrado")
    u = Usuario(
        nombre=data.nombre,
        email=data.email,
        password_hash=hash_password(data.password),
        rol=data.rol,
    )
    db.add(u)
    db.commit()
    db.refresh(u)
    return u


@router.get("/me", response_model=UsuarioOut)
def me(user: Annotated[Usuario, Depends(get_current_user)]):
    return user
