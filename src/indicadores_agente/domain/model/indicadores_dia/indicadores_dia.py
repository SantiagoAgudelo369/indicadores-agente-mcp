"""Indicadores de atención de un día."""

from datetime import date

from pydantic import BaseModel, Field, computed_field


class IndicadoresDia(BaseModel):
    """Resumen de un día de atención del agente."""

    fecha: date
    conversaciones: int = Field(ge=0)
    citas_agendadas: int = Field(ge=0)
    incidentes_abiertos: int = Field(ge=0)

    @computed_field  # type: ignore[prop-decorator]
    @property
    def tasa_agendamiento(self) -> float:
        """Citas agendadas por conversación, entre 0 y 1. Un día sin conversaciones da 0."""
        if self.conversaciones == 0:
            return 0.0
        return round(self.citas_agendadas / self.conversaciones, 4)
