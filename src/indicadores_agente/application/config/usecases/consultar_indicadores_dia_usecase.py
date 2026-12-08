"""Factory for ConsultarIndicadoresDiaUseCase — discovered by wireup when scanning the usecases package."""

from __future__ import annotations

import wireup

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository
from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase


@wireup.injectable
def consultar_indicadores_dia_usecase_factory(
    incidente_repository: IncidenteRepository,
    indicadores_dia_repository: IndicadoresDiaRepository,
) -> ConsultarIndicadoresDiaUseCase:
    """Construct ConsultarIndicadoresDiaUseCase with its gateway dependencies."""
    return ConsultarIndicadoresDiaUseCase(
        incidente_repository=incidente_repository,
        indicadores_dia_repository=indicadores_dia_repository,
    )
