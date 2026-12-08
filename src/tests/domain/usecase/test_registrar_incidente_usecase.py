"""Pruebas de RegistrarIncidenteUseCase con un repositorio simulado."""

from __future__ import annotations

from datetime import datetime
from unittest.mock import AsyncMock

import pytest

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.incidente.incidente import Incidente, IncidenteInvalido, Severidad
from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase


def _repositorio() -> AsyncMock:
    repositorio = AsyncMock(spec=IncidenteRepository)
    repositorio.registrar.side_effect = lambda titulo, severidad: Incidente(
        id=7, titulo=titulo, severidad=severidad, abierto_en=datetime(2026, 12, 1, 9, 0)
    )
    return repositorio


async def test_registra_con_titulo_limpio_y_severidad_normalizada() -> None:
    repositorio = _repositorio()

    incidente = await RegistrarIncidenteUseCase(incidente_repository=repositorio).execute(
        "  El agente   no respondió  ", " ALTA "
    )

    repositorio.registrar.assert_awaited_once_with("El agente no respondió", Severidad.ALTA)
    assert incidente.id == 7
    assert incidente.estado == "abierto"


@pytest.mark.parametrize("titulo", ["", "   ", "abc", "x" * 201])
async def test_rechaza_titulos_muy_cortos_o_muy_largos(titulo: str) -> None:
    repositorio = _repositorio()

    with pytest.raises(IncidenteInvalido, match="título"):
        await RegistrarIncidenteUseCase(incidente_repository=repositorio).execute(titulo, "media")

    repositorio.registrar.assert_not_awaited()


async def test_rechaza_una_severidad_desconocida() -> None:
    repositorio = _repositorio()

    with pytest.raises(IncidenteInvalido, match="baja, media o alta"):
        await RegistrarIncidenteUseCase(incidente_repository=repositorio).execute("El agente no respondió", "urgente")

    repositorio.registrar.assert_not_awaited()
