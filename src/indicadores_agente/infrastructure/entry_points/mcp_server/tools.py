"""MCP tools binding — tools receive use cases through DI."""

from __future__ import annotations

from mcp.server.fastmcp import FastMCP
from wireup import Injected  # noqa: F401


async def bind_tools(
    mcp: FastMCP,
    # Declare use-case dependencies as: some_usecase: Injected[SomeUseCase]
    # Example: create_order: Injected[CreateOrderUseCase]
) -> None:
    """Bind all MCP tools to the server instance."""

    @mcp.tool("example_tool")
    async def example_tool(query: str) -> str:
        """Example tool stub — replace with your implementation."""
        return f"result for: {query}"

    @mcp.tool("indicadores_del_dia")
    async def indicadores_del_dia(fecha: str) -> str:
        """Indicadores de atencion de un dia: conversaciones, citas agendadas, tasa de agendamiento e incidentes abiertos"""
        raise NotImplementedError("Tool 'indicadores_del_dia' is not yet implemented.")

    @mcp.tool("incidentes_abiertos")
    async def incidentes_abiertos() -> str:
        """Lista los incidentes que siguen abiertos"""
        raise NotImplementedError("Tool 'incidentes_abiertos' is not yet implemented.")

    @mcp.tool("registrar_incidente")
    async def registrar_incidente(titulo: str, severidad: str) -> str:
        """Registra un incidente nuevo con severidad baja, media o alta"""
        raise NotImplementedError("Tool 'registrar_incidente' is not yet implemented.")
