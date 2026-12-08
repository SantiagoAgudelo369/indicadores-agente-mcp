"""Prueba de humo: confirma que un servidor que ya arrancó responde por MCP.

Uso:
    uv run python scripts/prueba_de_humo.py                      # http://127.0.0.1:8000
    uv run python scripts/prueba_de_humo.py http://otro-host:8000

Sale con código 0 si todo respondió y con 1 si algo falló, para poder usarla después de un despliegue.
"""

from __future__ import annotations

import asyncio
import json
import sys
import urllib.request

from mcp import ClientSession
from mcp.client.streamable_http import streamable_http_client

CONSULTAS = ("indicadores_del_dia", "incidentes_abiertos")


def revisar_salud(base: str) -> None:
    with urllib.request.urlopen(f"{base}/api/v1/health", timeout=5) as respuesta:
        print("Salud:", respuesta.read().decode())


async def revisar_mcp(base: str) -> None:
    async with (
        streamable_http_client(f"{base}/mcp") as (lectura, escritura, _),
        ClientSession(lectura, escritura) as mcp,
    ):
        await mcp.initialize()
        herramientas = await mcp.list_tools()
        print("Herramientas:", ", ".join(sorted(herramienta.name for herramienta in herramientas.tools)))
        for nombre in CONSULTAS:
            resultado = await mcp.call_tool(nombre, {})
            if resultado.isError:
                raise RuntimeError(f"La herramienta {nombre} devolvió un error: {resultado.content}")
            print(f"\n{nombre}:")
            print(json.dumps(resultado.structuredContent, ensure_ascii=False, indent=2))


def main() -> int:
    base = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8000").rstrip("/")
    try:
        revisar_salud(base)
        asyncio.run(revisar_mcp(base))
    except Exception as error:  # cualquier fallo cuenta como "no pasó"
        print(f"FALLÓ la prueba de humo contra {base}: {error}", file=sys.stderr)
        return 1
    print("\nPrueba de humo: OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
