"""SQLAlchemy driven adapter — async persistence boundary."""

from __future__ import annotations

from datetime import date

import wireup
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository

# Las consultas van en SQL a la vista y siempre con parámetros, nunca armando el texto a mano.
_SQL_CONVERSACIONES_DEL_DIA = text(
    """
    SELECT COUNT(*)
    FROM conversaciones
    WHERE fecha = :fecha
    """
)

_SQL_CITAS_DEL_DIA = text(
    """
    SELECT COUNT(*)
    FROM citas
    JOIN conversaciones ON conversaciones.id = citas.conversacion_id
    WHERE conversaciones.fecha = :fecha
    """
)


@wireup.injectable(as_type=IndicadoresDiaRepository)
class SQLAlchemyRepository(IndicadoresDiaRepository):
    """Adaptador SQLAlchemy que implementa IndicadoresDiaRepository.

    Recibe la fábrica de sesiones por inyección (ver sqlalchemy_config).
    """

    def __init__(self, sessions: async_sessionmaker[AsyncSession]) -> None:
        self._sessions = sessions

    async def ping(self) -> bool:
        """Lightweight DB connectivity check (SELECT 1)."""
        async with self._sessions() as session:
            await session.execute(text("SELECT 1"))
        return True

    async def contar_conversaciones(self, fecha: date) -> int:
        async with self._sessions() as session:
            resultado = await session.execute(_SQL_CONVERSACIONES_DEL_DIA, {"fecha": fecha.isoformat()})
        return int(resultado.scalar_one())

    async def contar_citas_agendadas(self, fecha: date) -> int:
        async with self._sessions() as session:
            resultado = await session.execute(_SQL_CITAS_DEL_DIA, {"fecha": fecha.isoformat()})
        return int(resultado.scalar_one())
