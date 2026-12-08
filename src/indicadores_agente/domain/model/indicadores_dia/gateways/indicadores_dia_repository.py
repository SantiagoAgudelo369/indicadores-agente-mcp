"""Puerto de lectura de la actividad diaria del agente."""

from abc import ABC, abstractmethod
from datetime import date


class IndicadoresDiaRepository(ABC):
    """Contrato que el dominio le pide a la base de datos. Lo implementa un adaptador."""

    @abstractmethod
    async def contar_conversaciones(self, fecha: date) -> int:
        """Conversaciones que el agente atendió ese día."""

    @abstractmethod
    async def contar_citas_agendadas(self, fecha: date) -> int:
        """Citas que salieron de las conversaciones de ese día."""
