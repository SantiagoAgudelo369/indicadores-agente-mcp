"""SQLAlchemy driven adapter — async persistence boundary."""

from __future__ import annotations

import wireup
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository


@wireup.injectable(as_type=IndicadoresDiaRepository)
class SQLAlchemyRepository(IndicadoresDiaRepository):
    """SQLAlchemy adapter implementing IndicadoresDiaRepository.

    Uses a session factory from DI (see sqlalchemy_config).
    Replace :meth:`ping` and add gateway methods as you implement the port.
    """

    def __init__(self, sessions: async_sessionmaker[AsyncSession]) -> None:
        self._sessions = sessions

    async def ping(self) -> bool:
        """Lightweight DB connectivity check (SELECT 1)."""
        async with self._sessions() as session:
            await session.execute(text("SELECT 1"))
        return True

    # Example method — uncomment and adapt:
    # async def find_by_id(self, item_id: int) -> ...:
    #     async with self._sessions() as session:
    #         return await session.get(ExampleItem, item_id)
