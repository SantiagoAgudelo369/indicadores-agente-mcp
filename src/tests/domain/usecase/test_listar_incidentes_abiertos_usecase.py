"""Tests for ListarIncidentesAbiertosUseCase."""

from __future__ import annotations

import pytest

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase


class _FakeIncidenteRepository(IncidenteRepository):
    """Minimal stub of IncidenteRepository for unit tests."""


async def test_listar_incidentes_abiertos_raises_not_implemented() -> None:

    use_case = ListarIncidentesAbiertosUseCase(
        incidente_repository=_FakeIncidenteRepository(),
    )
    with pytest.raises(NotImplementedError):
        await use_case.execute()
