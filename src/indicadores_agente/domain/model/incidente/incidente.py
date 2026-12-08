"""Incidente de la atención del agente."""

from datetime import datetime
from enum import StrEnum

from pydantic import BaseModel, Field, computed_field


class Severidad(StrEnum):
    """Qué tan grave es el incidente."""

    BAJA = "baja"
    MEDIA = "media"
    ALTA = "alta"


class IncidenteInvalido(ValueError):
    """Los datos para registrar un incidente no cumplen las reglas del dominio."""


class Incidente(BaseModel):
    """Algo que salió mal en la atención y que alguien debe revisar."""

    id: int
    titulo: str = Field(min_length=1, max_length=200)
    severidad: Severidad
    abierto_en: datetime
    cerrado_en: datetime | None = None

    @computed_field  # type: ignore[prop-decorator]
    @property
    def estado(self) -> str:
        """Un incidente sigue abierto mientras no tenga fecha de cierre."""
        return "abierto" if self.cerrado_en is None else "cerrado"
