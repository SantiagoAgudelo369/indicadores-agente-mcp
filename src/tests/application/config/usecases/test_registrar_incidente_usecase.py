"""Tests for registrar_incidente_usecase_factory."""

from __future__ import annotations

from indicadores_agente.application.config.usecases.registrar_incidente_usecase import (
    registrar_incidente_usecase_factory,
)
from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase


class _FakeIncidenteRepository(IncidenteRepository):
    """Minimal stub of IncidenteRepository for unit tests."""


def test_registrar_incidente_usecase_factory_creates_use_case() -> None:
    use_case = registrar_incidente_usecase_factory(
        incidente_repository=_FakeIncidenteRepository(),
    )
    assert isinstance(use_case, RegistrarIncidenteUseCase)
