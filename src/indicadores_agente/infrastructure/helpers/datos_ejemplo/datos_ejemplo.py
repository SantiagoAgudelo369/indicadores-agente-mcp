"""DatosEjemplo helper.

TODO lo que carga este módulo es INVENTADO para la demostración. No sale de ningún sistema real.

Infrastructure-only: this helper may be injected into driven adapters and entry points only.
It must never be injected into use cases or domain objects.
"""

from __future__ import annotations

from datetime import date, datetime, time, timedelta

import wireup
from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_models import (
    CitaORM,
    ConversacionORM,
    IncidenteORM,
)

MARCA = "[EJEMPLO]"
CANALES = ("whatsapp", "web", "instagram")

# (conversaciones, citas agendadas) de cada día. El primero es de hace 6 días y el último es de hoy.
ACTIVIDAD_POR_DIA = ((42, 11), (38, 9), (51, 15), (47, 12), (29, 6), (18, 4), (40, 10))

# (título, severidad, hace cuántos días se abrió, hace cuántos días se cerró o None si sigue abierto)
INCIDENTES: tuple[tuple[str, str, int, int | None], ...] = (
    ("La primera respuesta tardó más de 2 minutos", "media", 5, 4),
    ("El agente ofreció una hora que ya estaba ocupada", "alta", 3, None),
    ("La confirmación de la cita llegó dos veces", "baja", 2, 1),
    ("Una conversación quedó sin respuesta después de un audio", "media", 1, None),
    ("El recordatorio de la cita salió con la fecha mal escrita", "baja", 0, None),
)


def _momento(hoy: date, dias_atras: int, hora: int) -> datetime:
    return datetime.combine(hoy - timedelta(days=dias_atras), time(hora, 0))


class YaHayDatos(RuntimeError):
    """La base ya tiene filas y no se pidió reiniciarla."""


@wireup.injectable
class DatosEjemplo:
    """Carga una semana de actividad inventada para poder probar el servicio.

    Registered with wireup; injectable in infrastructure layers (driven adapters, entry points).
    Do NOT inject into use cases or domain — use a domain gateway instead.
    """

    def __init__(self, sessions: async_sessionmaker[AsyncSession]) -> None:
        self._sessions = sessions

    async def cargar(self, hoy: date, reiniciar: bool = False) -> dict[str, int]:
        """Carga 7 días que terminan en ``hoy`` y devuelve cuántas filas quedaron por tabla.

        Una base que ya tiene datos no se toca, salvo que se pida ``reiniciar``.
        """
        async with self._sessions() as session, session.begin():
            if await self._hay_datos(session):
                if not reiniciar:
                    raise YaHayDatos("La base ya tiene datos y no se tocó. Use --reiniciar para volver a cargarla.")
                for tabla in (CitaORM, ConversacionORM, IncidenteORM):
                    await session.execute(delete(tabla))

            dias_atras = range(len(ACTIVIDAD_POR_DIA) - 1, -1, -1)
            for atras, (conversaciones, citas) in zip(dias_atras, ACTIVIDAD_POR_DIA, strict=True):
                dia = hoy - timedelta(days=atras)
                filas = [ConversacionORM(fecha=dia, canal=CANALES[n % len(CANALES)]) for n in range(conversaciones)]
                session.add_all(filas)
                await session.flush()  # le pone id a cada conversación para poder enlazar su cita
                session.add_all(
                    CitaORM(conversacion_id=fila.id, fecha_cita=dia + timedelta(days=2)) for fila in filas[:citas]
                )

            session.add_all(
                IncidenteORM(
                    titulo=f"{MARCA} {titulo}",
                    severidad=severidad,
                    abierto_en=_momento(hoy, abierto, hora=9),
                    cerrado_en=None if cerrado is None else _momento(hoy, cerrado, hora=15),
                )
                for titulo, severidad, abierto, cerrado in INCIDENTES
            )

        return {
            "conversaciones": sum(conversaciones for conversaciones, _ in ACTIVIDAD_POR_DIA),
            "citas": sum(citas for _, citas in ACTIVIDAD_POR_DIA),
            "incidentes": len(INCIDENTES),
        }

    @staticmethod
    async def _hay_datos(session: AsyncSession) -> bool:
        for tabla in (ConversacionORM, IncidenteORM):
            if await session.scalar(select(func.count()).select_from(tabla)):
                return True
        return False
