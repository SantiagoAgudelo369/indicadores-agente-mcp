"""IncidenteRepository async driven adapter."""

from __future__ import annotations

from datetime import date, datetime

import wireup
from sqlalchemy import text
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.incidente.incidente import Incidente, Severidad
from indicadores_agente.infrastructure.driven_adapters.sqlalchemy.sqlalchemy_models import IncidenteORM

_SQL_ABIERTOS = text(
    """
    SELECT id, titulo, severidad, abierto_en, cerrado_en
    FROM incidentes
    WHERE cerrado_en IS NULL
    """
)

# Abierto al terminar el día: se abrió ese día o antes, y no se cerró o se cerró después.
_SQL_CONTAR_ABIERTOS_AL = text(
    """
    SELECT COUNT(*)
    FROM incidentes
    WHERE date(abierto_en) <= :fecha
      AND (cerrado_en IS NULL OR date(cerrado_en) > :fecha)
    """
)


@wireup.injectable(as_type=IncidenteRepository)
class IncidenteRepositoryAdapter(IncidenteRepository):
    """Adaptador que implementa IncidenteRepository sobre la misma base SQLAlchemy.

    Registered with wireup; discovered by package scan during container creation.
    """

    def __init__(self, sessions: async_sessionmaker[AsyncSession]) -> None:
        self._sessions = sessions

    async def listar_abiertos(self) -> list[Incidente]:
        async with self._sessions() as session:
            filas = (await session.execute(_SQL_ABIERTOS)).mappings().all()
        return [Incidente.model_validate(dict(fila)) for fila in filas]

    async def contar_abiertos_al(self, fecha: date) -> int:
        async with self._sessions() as session:
            resultado = await session.execute(_SQL_CONTAR_ABIERTOS_AL, {"fecha": fecha.isoformat()})
        return int(resultado.scalar_one())

    async def registrar(self, titulo: str, severidad: Severidad) -> Incidente:
        # Hora local del servidor, la misma referencia que usa la consulta "de hoy".
        fila = IncidenteORM(titulo=titulo, severidad=severidad.value, abierto_en=datetime.now())
        async with self._sessions() as session, session.begin():
            session.add(fila)
        return Incidente(id=fila.id, titulo=fila.titulo, severidad=severidad, abierto_en=fila.abierto_en)
