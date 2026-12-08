"""Tests for indicadores_agente.infrastructure.entry_points.mcp_server.tools."""

from __future__ import annotations

import inspect
from collections.abc import Awaitable, Callable
from datetime import date
from typing import Any
from unittest.mock import AsyncMock, MagicMock

import pytest

from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase
from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase
from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase
from indicadores_agente.infrastructure.entry_points.mcp_server.tools import bind_tools, leer_fecha

Herramienta = Callable[..., Awaitable[Any]]


class _Montaje:
    """Las herramientas registradas en un FastMCP simulado, con casos de uso simulados."""

    def __init__(self) -> None:
        self.herramientas: dict[str, Herramienta] = {}
        self.consultar = AsyncMock(spec=ConsultarIndicadoresDiaUseCase)
        self.listar = AsyncMock(spec=ListarIncidentesAbiertosUseCase)
        self.registrar = AsyncMock(spec=RegistrarIncidenteUseCase)
        self.mcp = MagicMock()
        self.mcp.tool = lambda nombre: lambda fn: self.herramientas.setdefault(nombre, fn)

    async def enlazar(self) -> _Montaje:
        await bind_tools(self.mcp, self.consultar, self.listar, self.registrar)
        return self


def test_bind_tools_is_async_callable() -> None:
    """bind_tools must be an async function (or wrap one via @inject)."""
    fn = getattr(bind_tools, "__wrapped__", bind_tools)
    assert inspect.iscoroutinefunction(fn), "bind_tools must be async"


async def test_registra_las_tres_herramientas() -> None:
    montaje = await _Montaje().enlazar()

    assert set(montaje.herramientas) == {"indicadores_del_dia", "incidentes_abiertos", "registrar_incidente"}


async def test_indicadores_del_dia_pasa_la_fecha_al_caso_de_uso() -> None:
    montaje = await _Montaje().enlazar()

    resultado = await montaje.herramientas["indicadores_del_dia"]("2026-12-01")

    montaje.consultar.execute.assert_awaited_once_with(date(2026, 12, 1))
    assert resultado is montaje.consultar.execute.return_value


async def test_indicadores_del_dia_sin_fecha_usa_hoy() -> None:
    montaje = await _Montaje().enlazar()

    await montaje.herramientas["indicadores_del_dia"]()

    montaje.consultar.execute.assert_awaited_once_with(date.today())


async def test_incidentes_abiertos_devuelve_lo_que_entrega_el_caso_de_uso() -> None:
    montaje = await _Montaje().enlazar()

    resultado = await montaje.herramientas["incidentes_abiertos"]()

    assert resultado is montaje.listar.execute.return_value


async def test_registrar_incidente_pasa_titulo_y_severidad() -> None:
    montaje = await _Montaje().enlazar()

    await montaje.herramientas["registrar_incidente"]("El agente no respondió", "alta")

    montaje.registrar.execute.assert_awaited_once_with("El agente no respondió", "alta")


@pytest.mark.parametrize("texto", [None, "", "   "])
def test_leer_fecha_sin_texto_es_hoy(texto: str | None) -> None:
    assert leer_fecha(texto) == date.today()


def test_leer_fecha_acepta_el_formato_iso() -> None:
    assert leer_fecha(" 2026-12-01 ") == date(2026, 12, 1)


@pytest.mark.parametrize("texto", ["01/12/2026", "ayer", "2026-13-01"])
def test_leer_fecha_rechaza_otros_formatos(texto: str) -> None:
    with pytest.raises(ValueError, match="AAAA-MM-DD"):
        leer_fecha(texto)
