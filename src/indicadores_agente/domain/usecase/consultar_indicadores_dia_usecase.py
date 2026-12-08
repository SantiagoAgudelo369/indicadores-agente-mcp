"""Caso de uso: consultar los indicadores de un día."""

from __future__ import annotations

from datetime import date

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository
from indicadores_agente.domain.model.indicadores_dia.gateways.indicadores_dia_repository import IndicadoresDiaRepository
from indicadores_agente.domain.model.indicadores_dia.indicadores_dia import IndicadoresDia


class ConsultarIndicadoresDiaUseCase:
    """Reúne los conteos del día y arma el resumen. La tasa la calcula el modelo."""

    def __init__(
        self,
        incidente_repository: IncidenteRepository,
        indicadores_dia_repository: IndicadoresDiaRepository,
    ) -> None:
        self._incidente_repository = incidente_repository
        self._indicadores_dia_repository = indicadores_dia_repository

    async def execute(self, fecha: date) -> IndicadoresDia:
        """Devuelve conversaciones, citas, tasa de agendamiento e incidentes abiertos de ese día."""
        return IndicadoresDia(
            fecha=fecha,
            conversaciones=await self._indicadores_dia_repository.contar_conversaciones(fecha),
            citas_agendadas=await self._indicadores_dia_repository.contar_citas_agendadas(fecha),
            incidentes_abiertos=await self._incidente_repository.contar_abiertos_al(fecha),
        )
