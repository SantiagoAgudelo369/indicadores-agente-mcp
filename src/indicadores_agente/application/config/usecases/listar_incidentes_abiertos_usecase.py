"""Factory for ListarIncidentesAbiertosUseCase — discovered by wireup when scanning the usecases package."""

from __future__ import annotations

import wireup

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase


@wireup.injectable
def listar_incidentes_abiertos_usecase_factory(
    incidente_repository: IncidenteRepository,
) -> ListarIncidentesAbiertosUseCase:
    """Construct ListarIncidentesAbiertosUseCase with its gateway dependencies."""
    return ListarIncidentesAbiertosUseCase(
        incidente_repository=incidente_repository,
    )
