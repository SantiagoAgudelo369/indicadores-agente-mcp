"""Pruebas de ListarIncidentesAbiertosUseCase con un repositorio simulado."""

from __future__ import annotations

from datetime import datetime
from unittest.mock import AsyncMock

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.incidente.incidente import Incidente, Severidad
from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase


def _incidente(id_: int, severidad: Severidad, dia: int) -> Incidente:
    return Incidente(id=id_, titulo=f"Incidente {id_}", severidad=severidad, abierto_en=datetime(2026, 12, dia, 9, 0))


async def test_ordena_por_severidad_y_luego_por_antiguedad() -> None:
    repositorio = AsyncMock(spec=IncidenteRepository)
    repositorio.listar_abiertos.return_value = [
        _incidente(1, Severidad.BAJA, dia=1),
        _incidente(2, Severidad.ALTA, dia=5),
        _incidente(3, Severidad.MEDIA, dia=2),
        _incidente(4, Severidad.ALTA, dia=3),
    ]

    abiertos = await ListarIncidentesAbiertosUseCase(incidente_repository=repositorio).execute()

    assert [incidente.id for incidente in abiertos] == [4, 2, 3, 1]


async def test_sin_incidentes_devuelve_lista_vacia() -> None:
    repositorio = AsyncMock(spec=IncidenteRepository)
    repositorio.listar_abiertos.return_value = []

    assert await ListarIncidentesAbiertosUseCase(incidente_repository=repositorio).execute() == []
