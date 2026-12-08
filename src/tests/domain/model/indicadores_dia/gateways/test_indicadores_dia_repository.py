"""Tests for IndicadoresDiaRepository gateway."""

from abc import ABC

from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository


def test_indicadores_dia_repository_is_abstract_contract() -> None:
    assert issubclass(IndicadoresDiaRepository, ABC)
