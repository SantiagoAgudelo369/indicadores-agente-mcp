"""IncidenteRepository async driven adapter."""

from __future__ import annotations

import wireup

from indicadores_agente.domain.model.incidente.gateways.incidente_repository import IncidenteRepository


@wireup.injectable(as_type=IncidenteRepository)
class IncidenteRepositoryAdapter(IncidenteRepository):
    """Adapter implementing IncidenteRepository.

    Registered with wireup; discovered by package scan during container creation.
    """

    async def execute(self) -> None:
        """Perform the adapter's primary operation.

        Raises:
            NotImplementedError: Replace with the concrete implementation.
        """
        raise NotImplementedError
