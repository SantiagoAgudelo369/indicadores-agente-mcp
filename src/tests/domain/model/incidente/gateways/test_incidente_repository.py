"""Tests for IncidenteRepository gateway."""

from abc import ABC

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository


def test_incidente_repository_is_abstract_contract() -> None:
    assert issubclass(IncidenteRepository, ABC)
