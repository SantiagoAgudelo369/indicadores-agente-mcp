"""Tests for consultar_indicadores_dia_usecase_factory."""

from __future__ import annotations

from indicadores_agente.application.config.usecases.consultar_indicadores_dia_usecase import (
    consultar_indicadores_dia_usecase_factory,
)
from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository
from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase


class _FakeIncidenteRepository(IncidenteRepository):
    """Minimal stub of IncidenteRepository for unit tests."""


class _FakeIndicadoresDiaRepository(IndicadoresDiaRepository):
    """Minimal stub of IndicadoresDiaRepository for unit tests."""


def test_consultar_indicadores_dia_usecase_factory_creates_use_case() -> None:
    use_case = consultar_indicadores_dia_usecase_factory(
        incidente_repository=_FakeIncidenteRepository(),
        indicadores_dia_repository=_FakeIndicadoresDiaRepository(),
    )
    assert isinstance(use_case, ConsultarIndicadoresDiaUseCase)
