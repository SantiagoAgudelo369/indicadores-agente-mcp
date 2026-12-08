"""Prueba de integración: un cliente MCP real llama las herramientas del servidor.

Recorre todas las capas sin simular nada: cliente MCP, herramientas, casos de uso,
adaptadores y una base SQLite en archivo cargada con los datos de ejemplo.
"""

from __future__ import annotations

from collections.abc import AsyncIterator
from datetime import date
from pathlib import Path
from typing import Any

import pytest
from mcp.server.fastmcp import FastMCP
from mcp.shared.memory import create_connected_server_and_client_session
from mcp.types import CallToolResult, TextContent
from wireup import inject_from_container

from indicadores_agente.application.config.wiring import create_container
from indicadores_agente.infrastructure.entry_points.mcp_server import tools
from indicadores_agente.infrastructure.helpers.datos_ejemplo.datos_ejemplo import DatosEjemplo

HOY = date(2026, 12, 1)


@pytest.fixture()
async def servidor(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> AsyncIterator[FastMCP]:
    """El servidor armado igual que en ``application/app.py``, sobre una base nueva con la semana de ejemplo."""
    monkeypatch.setenv("SQLALCHEMY_DATABASE_URL", f"sqlite+aiosqlite:///{tmp_path / 'integracion.db'}")
    container = create_container()
    mcp = FastMCP("indicadores-agente-prueba")
    try:
        await inject_from_container(container)(tools.bind_tools)(mcp)
        await (await container.get(DatosEjemplo)).cargar(HOY)
        yield mcp
    finally:
        await container.close()


def _texto(resultado: CallToolResult) -> str:
    return " ".join(bloque.text for bloque in resultado.content if isinstance(bloque, TextContent))


def _incidentes(resultado: CallToolResult) -> list[dict[str, Any]]:
    assert resultado.structuredContent is not None
    lista: list[dict[str, Any]] = resultado.structuredContent["result"]
    return lista


async def test_el_servidor_publica_las_tres_herramientas(servidor: FastMCP) -> None:
    async with create_connected_server_and_client_session(servidor) as cliente:
        herramientas = await cliente.list_tools()

    assert {herramienta.name for herramienta in herramientas.tools} == {
        "indicadores_del_dia",
        "incidentes_abiertos",
        "registrar_incidente",
    }


async def test_indicadores_del_dia_responde_con_los_datos_de_ejemplo(servidor: FastMCP) -> None:
    async with create_connected_server_and_client_session(servidor) as cliente:
        hoy = await cliente.call_tool("indicadores_del_dia", {"fecha": "2026-12-01"})
        hace_seis_dias = await cliente.call_tool("indicadores_del_dia", {"fecha": "2026-11-25"})
        sin_datos = await cliente.call_tool("indicadores_del_dia", {"fecha": "2026-01-15"})

    assert hoy.isError is False
    assert hoy.structuredContent == {
        "fecha": "2026-12-01",
        "conversaciones": 40,
        "citas_agendadas": 10,
        "incidentes_abiertos": 3,
        "tasa_agendamiento": 0.25,
    }
    assert hace_seis_dias.structuredContent == {
        "fecha": "2026-11-25",
        "conversaciones": 42,
        "citas_agendadas": 11,
        "incidentes_abiertos": 0,
        "tasa_agendamiento": 0.2619,
    }
    assert sin_datos.structuredContent == {
        "fecha": "2026-01-15",
        "conversaciones": 0,
        "citas_agendadas": 0,
        "incidentes_abiertos": 0,
        "tasa_agendamiento": 0.0,
    }


async def test_un_incidente_registrado_aparece_entre_los_abiertos(servidor: FastMCP) -> None:
    async with create_connected_server_and_client_session(servidor) as cliente:
        antes = await cliente.call_tool("incidentes_abiertos", {})
        nuevo = await cliente.call_tool(
            "registrar_incidente", {"titulo": "El agente dejó de contestar en la web", "severidad": "alta"}
        )
        despues = await cliente.call_tool("incidentes_abiertos", {})

    assert [incidente["severidad"] for incidente in _incidentes(antes)] == ["alta", "media", "baja"]
    assert nuevo.isError is False
    assert nuevo.structuredContent is not None
    assert nuevo.structuredContent["estado"] == "abierto"
    # Sigue el orden del caso de uso: primero los de severidad alta, y entre ellos el más antiguo.
    assert [incidente["titulo"] for incidente in _incidentes(despues)] == [
        "[EJEMPLO] El agente ofreció una hora que ya estaba ocupada",
        "El agente dejó de contestar en la web",
        "[EJEMPLO] Una conversación quedó sin respuesta después de un audio",
        "[EJEMPLO] El recordatorio de la cita salió con la fecha mal escrita",
    ]


async def test_los_datos_invalidos_vuelven_como_error_de_la_herramienta(servidor: FastMCP) -> None:
    async with create_connected_server_and_client_session(servidor) as cliente:
        severidad_mala = await cliente.call_tool(
            "registrar_incidente", {"titulo": "El agente dejó de contestar", "severidad": "urgente"}
        )
        fecha_mala = await cliente.call_tool("indicadores_del_dia", {"fecha": "01/12/2026"})
        abiertos = await cliente.call_tool("incidentes_abiertos", {})

    assert severidad_mala.isError is True
    assert "baja, media o alta" in _texto(severidad_mala)
    assert fecha_mala.isError is True
    assert "AAAA-MM-DD" in _texto(fecha_mala)
    assert len(_incidentes(abiertos)) == 3  # el intento fallido no guardó nada
