"""Tests for listar_incidentes_abiertos_usecase_factory."""

from __future__ import annotations

from unittest.mock import AsyncMock

from indicadores_agente.application.config.usecases.listar_incidentes_abiertos_usecase import (
    listar_incidentes_abiertos_usecase_factory,
)
from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase


def test_listar_incidentes_abiertos_usecase_factory_creates_use_case() -> None:
    use_case = listar_incidentes_abiertos_usecase_factory(
        incidente_repository=AsyncMock(spec=IncidenteRepository),
    )
    assert isinstance(use_case, ListarIncidentesAbiertosUseCase)
