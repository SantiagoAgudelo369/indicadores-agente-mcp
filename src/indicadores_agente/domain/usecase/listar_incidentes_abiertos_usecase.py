"""ListarIncidentesAbiertos use case."""

from __future__ import annotations

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository


class ListarIncidentesAbiertosUseCase:
    """ListarIncidentesAbiertos async use case."""

    def __init__(
        self,
        incidente_repository: IncidenteRepository,
    ) -> None:
        self._incidente_repository = incidente_repository

    async def execute(self) -> None:
        """Execute the use case."""
        raise NotImplementedError
