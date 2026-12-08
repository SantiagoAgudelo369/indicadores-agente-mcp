"""Tests for SQLAlchemyRepository — real async SQLite engine (no mocks)."""

from __future__ import annotations

from datetime import date

from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_models import CitaORM, ConversacionORM
from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_repository import (
    SQLAlchemyRepository,
)

LUNES = date(2026, 11, 30)
MARTES = date(2026, 12, 1)


async def _sembrar(sessions: async_sessionmaker[AsyncSession]) -> None:
    """Lunes: 3 conversaciones y 2 citas. Martes: 1 conversación sin cita."""
    async with sessions() as session, session.begin():
        lunes = [ConversacionORM(fecha=LUNES, canal="whatsapp") for _ in range(3)]
        session.add_all([*lunes, ConversacionORM(fecha=MARTES, canal="web")])
        await session.flush()
        session.add_all(CitaORM(conversacion_id=fila.id, fecha_cita=MARTES) for fila in lunes[:2])


async def test_ping_returns_true(sessions: async_sessionmaker[AsyncSession]) -> None:
    repo = SQLAlchemyRepository(sessions)
    assert await repo.ping() is True


async def test_cuenta_las_conversaciones_de_cada_dia(sessions: async_sessionmaker[AsyncSession]) -> None:
    await _sembrar(sessions)
    repo = SQLAlchemyRepository(sessions)

    assert await repo.contar_conversaciones(LUNES) == 3
    assert await repo.contar_conversaciones(MARTES) == 1


async def test_cuenta_las_citas_por_el_dia_de_la_conversacion(sessions: async_sessionmaker[AsyncSession]) -> None:
    await _sembrar(sessions)
    repo = SQLAlchemyRepository(sessions)

    assert await repo.contar_citas_agendadas(LUNES) == 2
    assert await repo.contar_citas_agendadas(MARTES) == 0


async def test_un_dia_sin_datos_cuenta_cero(sessions: async_sessionmaker[AsyncSession]) -> None:
    repo = SQLAlchemyRepository(sessions)

    assert await repo.contar_conversaciones(LUNES) == 0
    assert await repo.contar_citas_agendadas(LUNES) == 0
