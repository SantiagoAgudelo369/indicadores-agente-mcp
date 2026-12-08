"""Tests for Incidente domain model."""

from indicadores_agente.domain.model.incidente.incidente import Incidente


def test_incidente_can_be_instantiated() -> None:
    instance = Incidente()
    assert instance is not None
