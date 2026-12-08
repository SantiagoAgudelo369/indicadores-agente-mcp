"""Tests for ConsultarIndicadoresDiaUseCase."""

from __future__ import annotations

import pytest

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository
from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase


class _FakeIncidenteRepository(IncidenteRepository):
    """Minimal stub of IncidenteRepository for unit tests."""


class _FakeIndicadoresDiaRepository(IndicadoresDiaRepository):
    """Minimal stub of IndicadoresDiaRepository for unit tests."""


async def test_consultar_indicadores_dia_raises_not_implemented() -> None:

    use_case = ConsultarIndicadoresDiaUseCase(
        incidente_repository=_FakeIncidenteRepository(),
        indicadores_dia_repository=_FakeIndicadoresDiaRepository(),
    )
    with pytest.raises(NotImplementedError):
        await use_case.execute()
