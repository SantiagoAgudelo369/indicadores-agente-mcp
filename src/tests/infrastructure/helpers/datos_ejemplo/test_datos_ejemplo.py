"""Tests for DatosEjemplo."""

from indicadores_agente.infrastructure.helpers.datos_ejemplo.datos_ejemplo import DatosEjemplo


def test_datos_ejemplo_instantiation() -> None:
    helper = DatosEjemplo()
    assert helper is not None
