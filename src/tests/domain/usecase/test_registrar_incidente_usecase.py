"""Tests for RegistrarIncidenteUseCase."""

from __future__ import annotations

import pytest

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase


class _FakeIncidenteRepository(IncidenteRepository):
    """Minimal stub of IncidenteRepository for unit tests."""


async def test_registrar_incidente_raises_not_implemented() -> None:

    use_case = RegistrarIncidenteUseCase(
        incidente_repository=_FakeIncidenteRepository(),
    )
    with pytest.raises(NotImplementedError):
        await use_case.execute()
