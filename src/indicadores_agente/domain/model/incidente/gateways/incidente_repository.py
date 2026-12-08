"""Puerto de lectura y escritura de incidentes."""

from abc import ABC, abstractmethod
from datetime import date

from indicadores_agente.domain.model.incidente.incidente import Incidente, Severidad


class IncidenteRepository(ABC):
    """Contrato que el dominio le pide a la base de datos. Lo implementa un adaptador."""

    @abstractmethod
    async def listar_abiertos(self) -> list[Incidente]:
        """Incidentes que hoy no tienen fecha de cierre."""

    @abstractmethod
    async def contar_abiertos_al(self, fecha: date) -> int:
        """Incidentes que seguían abiertos al terminar ese día."""

    @abstractmethod
    async def registrar(self, titulo: str, severidad: Severidad) -> Incidente:
        """Guarda un incidente nuevo y lo devuelve con su id."""
