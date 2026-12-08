"""Pruebas del modelo IndicadoresDia."""

from datetime import date

import pytest
from pydantic import ValidationError

from indicadores_agente.domain.model.indicadores_dia.indicadores_dia import IndicadoresDia

DIA = date(2026, 12, 1)


def test_la_tasa_es_citas_sobre_conversaciones() -> None:
    indicadores = IndicadoresDia(fecha=DIA, conversaciones=40, citas_agendadas=10, incidentes_abiertos=3)
    assert indicadores.tasa_agendamiento == 0.25


def test_la_tasa_se_redondea_a_cuatro_decimales() -> None:
    indicadores = IndicadoresDia(fecha=DIA, conversaciones=3, citas_agendadas=1, incidentes_abiertos=0)
    assert indicadores.tasa_agendamiento == 0.3333


def test_un_dia_sin_conversaciones_tiene_tasa_cero() -> None:
    indicadores = IndicadoresDia(fecha=DIA, conversaciones=0, citas_agendadas=0, incidentes_abiertos=0)
    assert indicadores.tasa_agendamiento == 0.0


def test_la_tasa_sale_en_la_respuesta() -> None:
    indicadores = IndicadoresDia(fecha=DIA, conversaciones=40, citas_agendadas=10, incidentes_abiertos=3)
    assert indicadores.model_dump(mode="json") == {
        "fecha": "2026-12-01",
        "conversaciones": 40,
        "citas_agendadas": 10,
        "incidentes_abiertos": 3,
        "tasa_agendamiento": 0.25,
    }


def test_no_acepta_conteos_negativos() -> None:
    with pytest.raises(ValidationError):
        IndicadoresDia(fecha=DIA, conversaciones=-1, citas_agendadas=0, incidentes_abiertos=0)
