"""Pruebas de ConsultarIndicadoresDiaUseCase con repositorios simulados."""

from __future__ import annotations

from datetime import date
from unittest.mock import AsyncMock

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository
from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase

DIA = date(2026, 12, 1)


def _caso_de_uso(conversaciones: int, citas: int, abiertos: int) -> tuple[ConsultarIndicadoresDiaUseCase, AsyncMock]:
    actividad = AsyncMock(spec=IndicadoresDiaRepository)
    actividad.contar_conversaciones.return_value = conversaciones
    actividad.contar_citas_agendadas.return_value = citas
    incidentes = AsyncMock(spec=IncidenteRepository)
    incidentes.contar_abiertos_al.return_value = abiertos
    caso = ConsultarIndicadoresDiaUseCase(incidente_repository=incidentes, indicadores_dia_repository=actividad)
    return caso, incidentes


async def test_arma_el_resumen_con_los_conteos_del_dia() -> None:
    caso, _ = _caso_de_uso(conversaciones=40, citas=10, abiertos=3)

    indicadores = await caso.execute(DIA)

    assert indicadores.fecha == DIA
    assert indicadores.conversaciones == 40
    assert indicadores.citas_agendadas == 10
    assert indicadores.incidentes_abiertos == 3
    assert indicadores.tasa_agendamiento == 0.25


async def test_un_dia_sin_actividad_devuelve_ceros() -> None:
    caso, _ = _caso_de_uso(conversaciones=0, citas=0, abiertos=0)

    indicadores = await caso.execute(DIA)

    assert indicadores.conversaciones == 0
    assert indicadores.tasa_agendamiento == 0.0


async def test_cuenta_los_incidentes_abiertos_al_dia_consultado() -> None:
    caso, incidentes = _caso_de_uso(conversaciones=5, citas=1, abiertos=2)

    await caso.execute(DIA)

    incidentes.contar_abiertos_al.assert_awaited_once_with(DIA)
