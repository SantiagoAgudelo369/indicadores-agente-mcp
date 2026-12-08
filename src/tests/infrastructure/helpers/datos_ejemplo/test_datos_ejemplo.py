"""Tests for DatosEjemplo."""

from __future__ import annotations

from datetime import date

import pytest
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_models import (
    CitaORM,
    ConversacionORM,
    IncidenteORM,
)
from indicadores_agente.infrastructure.helpers.datos_ejemplo.datos_ejemplo import MARCA, DatosEjemplo, YaHayDatos

HOY = date(2026, 12, 1)
SEMANA = {"conversaciones": 265, "citas": 67, "incidentes": 5}


async def _filas(sessions: async_sessionmaker[AsyncSession]) -> dict[str, int | None]:
    async with sessions() as session:
        return {
            "conversaciones": await session.scalar(select(func.count()).select_from(ConversacionORM)),
            "citas": await session.scalar(select(func.count()).select_from(CitaORM)),
            "incidentes": await session.scalar(select(func.count()).select_from(IncidenteORM)),
        }


async def test_carga_una_semana_que_termina_hoy(sessions: async_sessionmaker[AsyncSession]) -> None:
    resumen = await DatosEjemplo(sessions).cargar(HOY)

    assert resumen == SEMANA
    assert await _filas(sessions) == SEMANA
    async with sessions() as session:
        dias = (await session.scalars(select(ConversacionORM.fecha).distinct().order_by(ConversacionORM.fecha))).all()
    assert dias[0] == date(2026, 11, 25)
    assert dias[-1] == HOY
    assert len(dias) == 7


async def test_todo_incidente_cargado_va_marcado_como_ejemplo(sessions: async_sessionmaker[AsyncSession]) -> None:
    await DatosEjemplo(sessions).cargar(HOY)

    async with sessions() as session:
        titulos = (await session.scalars(select(IncidenteORM.titulo))).all()
    assert all(titulo.startswith(MARCA) for titulo in titulos)


async def test_no_toca_una_base_que_ya_tiene_datos(sessions: async_sessionmaker[AsyncSession]) -> None:
    datos = DatosEjemplo(sessions)
    await datos.cargar(HOY)

    with pytest.raises(YaHayDatos):
        await datos.cargar(HOY)

    assert await _filas(sessions) == SEMANA


async def test_reiniciar_vuelve_a_cargar_sin_duplicar(sessions: async_sessionmaker[AsyncSession]) -> None:
    datos = DatosEjemplo(sessions)
    await datos.cargar(HOY)

    await datos.cargar(date(2026, 12, 2), reiniciar=True)

    assert await _filas(sessions) == SEMANA
