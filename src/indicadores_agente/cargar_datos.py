"""Carga los datos de ejemplo en la base configurada: ``uv run cargar-datos-ejemplo``."""

from __future__ import annotations

import argparse
import asyncio
from datetime import date

from indicadores_agente.application.config.wiring import create_container
from indicadores_agente.infrastructure.helpers.datos_ejemplo.datos_ejemplo import DatosEjemplo, YaHayDatos


async def cargar(reiniciar: bool) -> dict[str, int]:
    """Arma el contenedor, carga la semana de ejemplo que termina hoy y lo cierra."""
    container = create_container()
    try:
        datos = await container.get(DatosEjemplo)
        return await datos.cargar(date.today(), reiniciar=reiniciar)
    finally:
        await container.close()


def main() -> None:
    parser = argparse.ArgumentParser(description="Carga datos de EJEMPLO (inventados) para probar el servicio.")
    parser.add_argument("--reiniciar", action="store_true", help="borra lo que haya en las tablas y vuelve a cargar")
    args = parser.parse_args()
    try:
        resumen = asyncio.run(cargar(args.reiniciar))
    except YaHayDatos as aviso:
        print(aviso)
        return
    print(
        "Datos de EJEMPLO cargados (inventados): "
        f"{resumen['conversaciones']} conversaciones, {resumen['citas']} citas y {resumen['incidentes']} incidentes."
    )


if __name__ == "__main__":
    main()
