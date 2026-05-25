from datetime import datetime, date
from sqlalchemy import String, Integer, Boolean, ForeignKey, Date, DateTime, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from .database import Base


class Cafeteria(Base):
    __tablename__ = "cafeterias"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(80), unique=True)
    ubicacion: Mapped[str | None] = mapped_column(String(120), nullable=True)
    activo: Mapped[bool] = mapped_column(Boolean, default=True)

    menus: Mapped[list["Menu"]] = relationship(back_populates="cafeteria", cascade="all, delete-orphan")


class Menu(Base):
    __tablename__ = "menus"
    id: Mapped[int] = mapped_column(primary_key=True)
    cafeteria_id: Mapped[int] = mapped_column(ForeignKey("cafeterias.id"))
    fecha: Mapped[date] = mapped_column(Date)
    descripcion: Mapped[str] = mapped_column(Text)

    cafeteria: Mapped["Cafeteria"] = relationship(back_populates="menus")
    encuesta: Mapped["Encuesta"] = relationship(back_populates="menu", uselist=False, cascade="all, delete-orphan")


class Encuesta(Base):
    __tablename__ = "encuestas"
    id: Mapped[int] = mapped_column(primary_key=True)
    menu_id: Mapped[int] = mapped_column(ForeignKey("menus.id"), unique=True)
    fecha_emision: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    qr_token: Mapped[str] = mapped_column(String(64), unique=True, index=True)
    activo: Mapped[bool] = mapped_column(Boolean, default=True)

    menu: Mapped["Menu"] = relationship(back_populates="encuesta")
    respuestas: Mapped[list["Respuesta"]] = relationship(back_populates="encuesta", cascade="all, delete-orphan")


class Respuesta(Base):
    __tablename__ = "respuestas"
    id: Mapped[int] = mapped_column(primary_key=True)
    encuesta_id: Mapped[int] = mapped_column(ForeignKey("encuestas.id"))
    sabor: Mapped[int] = mapped_column(Integer)
    porcion: Mapped[int] = mapped_column(Integer)
    higiene: Mapped[int] = mapped_column(Integer)
    atencion: Mapped[int] = mapped_column(Integer)
    comentario: Mapped[str | None] = mapped_column(String(280), nullable=True)
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
    device_hash: Mapped[str] = mapped_column(String(64), index=True)

    encuesta: Mapped["Encuesta"] = relationship(back_populates="respuestas")


class Usuario(Base):
    __tablename__ = "usuarios"
    id: Mapped[int] = mapped_column(primary_key=True)
    nombre: Mapped[str] = mapped_column(String(120))
    email: Mapped[str] = mapped_column(String(120), unique=True, index=True)
    password_hash: Mapped[str] = mapped_column(String(128))
    rol: Mapped[str] = mapped_column(String(20))  # 'autoridad' | 'administrador'


class Auditoria(Base):
    __tablename__ = "auditoria"
    id: Mapped[int] = mapped_column(primary_key=True)
    usuario_id: Mapped[int | None] = mapped_column(ForeignKey("usuarios.id"), nullable=True)
    accion: Mapped[str] = mapped_column(String(50))
    recurso: Mapped[str] = mapped_column(String(120))
    timestamp: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)
