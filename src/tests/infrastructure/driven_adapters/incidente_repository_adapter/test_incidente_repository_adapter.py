"""Tests for IncidenteRepositoryAdapter — SQLite real en memoria, sin simulaciones."""

from __future__ import annotations

from datetime import date, datetime

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.domain.model.incidente.incidente import Severidad
from indicadores_agente.infrastructure.driven_adapters.incidente_repository_adapter.adapter import (
    IncidenteRepositoryAdapter,
)
from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_models import IncidenteORM


@pytest.fixture()
async def adapter(sessions: async_sessionmaker[AsyncSession]) -> IncidenteRepositoryAdapter:
    """Dos incidentes: uno abierto desde el 1-dic y otro abierto el 2-dic que se cerró el 4-dic."""
    async with sessions() as session, session.begin():
        session.add_all(
            [
                IncidenteORM(titulo="Sigue abierto", severidad="alta", abierto_en=datetime(2026, 12, 1, 9, 0)),
                IncidenteORM(
                    titulo="Ya se cerró",
                    severidad="baja",
                    abierto_en=datetime(2026, 12, 2, 9, 0),
                    cerrado_en=datetime(2026, 12, 4, 15, 0),
                ),
            ]
        )
    return IncidenteRepositoryAdapter(sessions)


async def test_lista_solo_los_que_no_tienen_cierre(adapter: IncidenteRepositoryAdapter) -> None:
    abiertos = await adapter.listar_abiertos()

    assert [incidente.titulo for incidente in abiertos] == ["Sigue abierto"]
    assert abiertos[0].severidad is Severidad.ALTA
    assert abiertos[0].abierto_en == datetime(2026, 12, 1, 9, 0)
    assert abiertos[0].estado == "abierto"


@pytest.mark.parametrize(
    ("fecha", "esperados"),
    [
        (date(2026, 11, 30), 0),  # todavía no se había abierto ninguno
        (date(2026, 12, 1), 1),
        (date(2026, 12, 3), 2),  # los dos abiertos
        (date(2026, 12, 4), 1),  # el día en que se cierra ya no cuenta como abierto
        (date(2026, 12, 9), 1),
    ],
)
async def test_cuenta_los_abiertos_al_cierre_de_un_dia(
    adapter: IncidenteRepositoryAdapter, fecha: date, esperados: int
) -> None:
    assert await adapter.contar_abiertos_al(fecha) == esperados


async def test_registrar_guarda_y_devuelve_el_incidente_con_id(adapter: IncidenteRepositoryAdapter) -> None:
    nuevo = await adapter.registrar("El agente repitió el saludo", Severidad.MEDIA)

    assert nuevo.id == 3
    assert nuevo.estado == "abierto"
    assert "El agente repitió el saludo" in [incidente.titulo for incidente in await adapter.listar_abiertos()]
