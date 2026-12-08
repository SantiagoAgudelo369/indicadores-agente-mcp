"""Factory for RegistrarIncidenteUseCase — discovered by wireup when scanning the usecases package."""

from __future__ import annotations

import wireup

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase


@wireup.injectable
def registrar_incidente_usecase_factory(
    incidente_repository: IncidenteRepository,
) -> RegistrarIncidenteUseCase:
    """Construct RegistrarIncidenteUseCase with its gateway dependencies."""
    return RegistrarIncidenteUseCase(
        incidente_repository=incidente_repository,
    )
