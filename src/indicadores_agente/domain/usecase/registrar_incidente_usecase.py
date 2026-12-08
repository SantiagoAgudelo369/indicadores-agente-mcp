"""Caso de uso: registrar un incidente."""

from __future__ import annotations

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.incidente.incidente import Incidente, IncidenteInvalido, Severidad

TITULO_MINIMO = 5
TITULO_MAXIMO = 200


class RegistrarIncidenteUseCase:
    """Valida los datos de un incidente nuevo y lo guarda."""

    def __init__(
        self,
        incidente_repository: IncidenteRepository,
    ) -> None:
        self._incidente_repository = incidente_repository

    async def execute(self, titulo: str, severidad: str) -> Incidente:
        """Registra el incidente. Si el título o la severidad no sirven, lanza IncidenteInvalido."""
        titulo_limpio = " ".join(titulo.split())
        if not TITULO_MINIMO <= len(titulo_limpio) <= TITULO_MAXIMO:
            raise IncidenteInvalido(f"El título debe tener entre {TITULO_MINIMO} y {TITULO_MAXIMO} caracteres.")
        try:
            nivel = Severidad(severidad.strip().lower())
        except ValueError:
            raise IncidenteInvalido("La severidad debe ser baja, media o alta.") from None
        return await self._incidente_repository.registrar(titulo_limpio, nivel)
