"""Tests for IndicadoresDia domain model."""

from indicadores_agente.domain.model.indicadores_dia.indicadores_dia import IndicadoresDia


def test_indicadores_dia_can_be_instantiated() -> None:
    instance = IndicadoresDia()
    assert instance is not None
