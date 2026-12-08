"""MCP composition root — creates the FastMCP instance and Starlette ASGI app."""

from __future__ import annotations

from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from mcp.server.fastmcp import FastMCP
from starlette.applications import Starlette
from starlette.routing import Mount
from wireup import inject_from_container

from indicadores_agente.application.config.wiring import create_container
from indicadores_agente.infrastructure.entry_points.mcp_server import routes, tools

# Module-level FastMCP instance; infrastructure routes (health check, etc.) are bound here.
mcp: FastMCP = FastMCP("indicadores-agente", stateless_http=True)
routes.bind_routes(mcp)


@asynccontextmanager
async def lifespan(_app: Starlette) -> AsyncIterator[None]:
    """Warm up the wireup container, inject use cases into tools, then serve."""
    container = create_container()
    try:
        await inject_from_container(container)(tools.bind_tools)(mcp)
        async with mcp.session_manager.run():
            yield
    finally:
        await container.close()


def start_server() -> Starlette:
    """Return a Starlette ASGI application wrapping the FastMCP instance."""
    return Starlette(
        routes=[Mount("/", app=mcp.streamable_http_app())],
        lifespan=lifespan,
    )
