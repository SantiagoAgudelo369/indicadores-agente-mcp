"""Test fixtures for the generated project."""

from __future__ import annotations

from collections.abc import AsyncIterator

import pytest
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker, create_async_engine
from sqlalchemy.pool import StaticPool

from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_models import Base


@pytest.fixture(autouse=True)
def sqlalchemy_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SQLALCHEMY_DATABASE_URL", "sqlite+aiosqlite:///:memory:")


@pytest.fixture()
async def sessions() -> AsyncIterator[async_sessionmaker[AsyncSession]]:
    """Base SQLite en memoria, con las tablas creadas y vacía en cada prueba."""
    engine = create_async_engine(
        "sqlite+aiosqlite:///:memory:",
        connect_args={"check_same_thread": False},
        poolclass=StaticPool,
    )
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield async_sessionmaker(engine, expire_on_commit=False)
    await engine.dispose()
