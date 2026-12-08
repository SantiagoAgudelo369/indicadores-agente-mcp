"""Tests for IncidenteRepositoryAdapter."""

from __future__ import annotations

import pytest

from indicadores_agente.infrastructure.driven_adapters.incidente_repository_adapter.adapter import (
    IncidenteRepositoryAdapter,
)


@pytest.fixture()
def adapter() -> IncidenteRepositoryAdapter:
    return IncidenteRepositoryAdapter()


@pytest.mark.asyncio
async def test_incidente_repository_adapter_adapter_execute_raises_not_implemented(
    adapter: IncidenteRepositoryAdapter,
) -> None:
    with pytest.raises(NotImplementedError):
        await adapter.execute()
