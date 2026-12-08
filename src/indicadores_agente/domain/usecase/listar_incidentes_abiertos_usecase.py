"""Caso de uso: listar los incidentes abiertos."""

from __future__ import annotations

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.incidente.incidente import Incidente, Severidad

_PRIORIDAD = {Severidad.ALTA: 0, Severidad.MEDIA: 1, Severidad.BAJA: 2}


class ListarIncidentesAbiertosUseCase:
    """Entrega los incidentes abiertos en el orden en que conviene atenderlos."""

    def __init__(
        self,
        incidente_repository: IncidenteRepository,
    ) -> None:
        self._incidente_repository = incidente_repository

    async def execute(self) -> list[Incidente]:
        """Primero los más graves; con la misma severidad, el más antiguo va antes."""
        abiertos = await self._incidente_repository.listar_abiertos()
        return sorted(abiertos, key=lambda incidente: (_PRIORIDAD[incidente.severidad], incidente.abierto_en))
