"""Tests for the wireup DI container."""

from __future__ import annotations

import pytest
from wireup.errors import WireupError

from indicadores_agente.application.config.wiring import create_container

# Gateways required by use-case factories that no adapter implements yet.
# Maintained by `scaffold guc`, `scaffold gda` and `scaffold dm`; do not edit by hand.
# While non-empty, wireup rejects the whole graph, so every test here is an expected failure.
MISSING_ADAPTERS: list[str] = []

pytestmark = pytest.mark.xfail(
    bool(MISSING_ADAPTERS),
    raises=WireupError,
    strict=True,
    reason="No adapter implements: " + ", ".join(MISSING_ADAPTERS) + ". Run `scaffold gda --gateway <gateway>`.",
)


async def test_container_creates_successfully() -> None:
    """create_container() must build the whole dependency graph."""
    container = create_container()
    await container.close()


async def test_container_resolves_consultar_indicadores_dia_usecase() -> None:
    """Container must resolve ConsultarIndicadoresDiaUseCase through the wireup DI graph."""
    from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase

    container = create_container()
    try:
        await container.get(ConsultarIndicadoresDiaUseCase)
    finally:
        await container.close()


async def test_container_resolves_listar_incidentes_abiertos_usecase() -> None:
    """Container must resolve ListarIncidentesAbiertosUseCase through the wireup DI graph."""
    from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase

    container = create_container()
    try:
        await container.get(ListarIncidentesAbiertosUseCase)
    finally:
        await container.close()


async def test_container_resolves_registrar_incidente_usecase() -> None:
    """Container must resolve RegistrarIncidenteUseCase through the wireup DI graph."""
    from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase

    container = create_container()
    try:
        await container.get(RegistrarIncidenteUseCase)
    finally:
        await container.close()


async def test_container_resolves_sqlalchemy() -> None:
    """Container must resolve IndicadoresDiaRepository through the sqlalchemy adapter."""
    from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import (
        IndicadoresDiaRepository,
    )

    container = create_container()
    try:
        await container.get(IndicadoresDiaRepository)
    finally:
        await container.close()


async def test_container_resolves_incidente_repository_adapter() -> None:
    """Container must resolve IncidenteRepository through the incidente_repository_adapter adapter."""
    from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository

    container = create_container()
    try:
        await container.get(IncidenteRepository)
    finally:
        await container.close()
