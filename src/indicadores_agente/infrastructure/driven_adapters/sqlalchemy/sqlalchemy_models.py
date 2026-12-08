"""SQLAlchemy declarative base and ORM models."""

from __future__ import annotations

from datetime import date, datetime

from sqlalchemy import Date, DateTime, ForeignKey, String
from sqlalchemy.orm import DeclarativeBase, Mapped, mapped_column


class Base(DeclarativeBase):
    """Shared declarative base for all ORM models in this adapter.

    Pass ``Base.metadata`` to Alembic env.py or use
    ``await conn.run_sync(Base.metadata.create_all)`` in tests.
    """


class ConversacionORM(Base):
    """Una conversación que atendió el agente."""

    __tablename__ = "conversaciones"

    id: Mapped[int] = mapped_column(primary_key=True)
    fecha: Mapped[date] = mapped_column(Date, index=True)
    canal: Mapped[str] = mapped_column(String(30))


class CitaORM(Base):
    """La cita que salió de una conversación. Una conversación agenda máximo una."""

    __tablename__ = "citas"

    id: Mapped[int] = mapped_column(primary_key=True)
    conversacion_id: Mapped[int] = mapped_column(ForeignKey("conversaciones.id"), unique=True)
    fecha_cita: Mapped[date] = mapped_column(Date)


class IncidenteORM(Base):
    """Un incidente de la atención. Sin ``cerrado_en`` sigue abierto."""

    __tablename__ = "incidentes"

    id: Mapped[int] = mapped_column(primary_key=True)
    titulo: Mapped[str] = mapped_column(String(200))
    severidad: Mapped[str] = mapped_column(String(10))
    abierto_en: Mapped[datetime] = mapped_column(DateTime)
    cerrado_en: Mapped[datetime | None] = mapped_column(DateTime, nullable=True)
