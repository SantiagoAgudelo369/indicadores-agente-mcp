"""MCP tools binding — tools receive use cases through DI."""

from __future__ import annotations

from datetime import date

from mcp.server.fastmcp import FastMCP
from wireup import Injected

from indicadores_agente.domain.model.incidente.incidente import Incidente
from indicadores_agente.domain.model.indicadores_dia.indicadores_dia import IndicadoresDia
from indicadores_agente.domain.usecase.consultar_indicadores_dia_usecase import ConsultarIndicadoresDiaUseCase
from indicadores_agente.domain.usecase.listar_incidentes_abiertos_usecase import ListarIncidentesAbiertosUseCase
from indicadores_agente.domain.usecase.registrar_incidente_usecase import RegistrarIncidenteUseCase


def leer_fecha(fecha: str | None) -> date:
    """Convierte el texto que llega por MCP en una fecha. Sin texto, es hoy."""
    if fecha is None or not fecha.strip():
        return date.today()
    try:
        return date.fromisoformat(fecha.strip())
    except ValueError:
        raise ValueError("La fecha debe venir como AAAA-MM-DD, por ejemplo 2026-12-08.") from None


async def bind_tools(
    mcp: FastMCP,
    consultar_indicadores_dia: Injected[ConsultarIndicadoresDiaUseCase],
    listar_incidentes_abiertos: Injected[ListarIncidentesAbiertosUseCase],
    registrar_incidente_usecase: Injected[RegistrarIncidenteUseCase],
) -> None:
    """Bind all MCP tools to the server instance."""

    @mcp.tool("indicadores_del_dia")
    async def indicadores_del_dia(fecha: str | None = None) -> IndicadoresDia:
        """Indicadores de un día: conversaciones, citas agendadas, tasa de agendamiento e incidentes abiertos.

        La fecha va como AAAA-MM-DD. Si no se envía, se usa el día de hoy.
        """
        return await consultar_indicadores_dia.execute(leer_fecha(fecha))

    @mcp.tool("incidentes_abiertos")
    async def incidentes_abiertos() -> list[Incidente]:
        """Lista los incidentes que siguen abiertos, del más grave al menos grave."""
        return await listar_incidentes_abiertos.execute()

    @mcp.tool("registrar_incidente")
    async def registrar_incidente(titulo: str, severidad: str) -> Incidente:
        """Registra un incidente nuevo. La severidad es baja, media o alta."""
        return await registrar_incidente_usecase.execute(titulo, severidad)
