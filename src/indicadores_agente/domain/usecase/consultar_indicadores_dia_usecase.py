"""ConsultarIndicadoresDia use case."""

from __future__ import annotations

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository


class ConsultarIndicadoresDiaUseCase:
    """ConsultarIndicadoresDia async use case."""

    def __init__(
        self,
        incidente_repository: IncidenteRepository,
        indicadores_dia_repository: IndicadoresDiaRepository,
    ) -> None:
        self._incidente_repository = incidente_repository
        self._indicadores_dia_repository = indicadores_dia_repository

    async def execute(self) -> None:
        """Execute the use case."""
        raise NotImplementedError
