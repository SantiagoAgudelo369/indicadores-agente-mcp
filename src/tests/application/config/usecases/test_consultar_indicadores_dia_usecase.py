"""Tests for consultar_indicadores_dia_usecase_factory."""

from __future__ import annotations

from unittest.mock import AsyncMock

from indicadores_agente.application.config.usecases.consultar_indicadores_dia_usecase import (
    consultar_indicadores_dia_usecase_factory,
)
from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository
from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase


def test_consultar_indicadores_dia_usecase_factory_creates_use_case() -> None:
    use_case = consultar_indicadores_dia_usecase_factory(
        incidente_repository=AsyncMock(spec=IncidenteRepository),
        indicadores_dia_repository=AsyncMock(spec=IndicadoresDiaRepository),
    )
    assert isinstance(use_case, ConsultarIndicadoresDiaUseCase)
