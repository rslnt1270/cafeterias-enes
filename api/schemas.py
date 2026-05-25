from datetime import datetime, date
from pydantic import BaseModel, Field, EmailStr, ConfigDict


# ---------- Cafeteria ----------
class CafeteriaBase(BaseModel):
    nombre: str = Field(min_length=2, max_length=80)
    ubicacion: str | None = None
    activo: bool = True


class CafeteriaCreate(CafeteriaBase):
    pass


class CafeteriaOut(CafeteriaBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Menu ----------
class MenuBase(BaseModel):
    cafeteria_id: int
    fecha: date
    descripcion: str = Field(min_length=2)


class MenuCreate(MenuBase):
    pass


class MenuOut(MenuBase):
    id: int
    model_config = ConfigDict(from_attributes=True)


# ---------- Encuesta ----------
class EncuestaOut(BaseModel):
    id: int
    menu_id: int
    qr_token: str
    fecha_emision: datetime
    activo: bool
    model_config = ConfigDict(from_attributes=True)


class EncuestaPublica(BaseModel):
    """Payload mostrado al alumno al escanear el QR (sin login). RF-04."""
    encuesta_id: int
    cafeteria: str
    fecha_menu: date
    descripcion_menu: str


# ---------- Respuesta ----------
class RespuestaCreate(BaseModel):
    sabor: int = Field(ge=1, le=5)
    porcion: int = Field(ge=1, le=5)
    higiene: int = Field(ge=1, le=5)
    atencion: int = Field(ge=1, le=5)
    comentario: str | None = Field(default=None, max_length=280)


class RespuestaOut(RespuestaCreate):
    id: int
    encuesta_id: int
    timestamp: datetime
    model_config = ConfigDict(from_attributes=True)


# ---------- Usuario / Auth ----------
class UsuarioCreate(BaseModel):
    nombre: str
    email: EmailStr
    password: str = Field(min_length=8)
    rol: str = Field(pattern="^(autoridad|administrador)$")


class UsuarioOut(BaseModel):
    id: int
    nombre: str
    email: EmailStr
    rol: str
    model_config = ConfigDict(from_attributes=True)


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


# ---------- Reportes ----------
class ResumenCafeteria(BaseModel):
    cafeteria_id: int
    cafeteria: str
    respuestas: int
    promedio_general: float | None
    sabor: float | None
    porcion: float | None
    higiene: float | None
    atencion: float | None
