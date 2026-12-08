"""Pruebas del modelo Incidente."""

from datetime import datetime

import pytest
from pydantic import ValidationError

from indicadores_agente.domain.model.incidente.incidente import Incidente, Severidad

ABIERTO_EN = datetime(2026, 12, 1, 9, 0)


def test_sin_fecha_de_cierre_esta_abierto() -> None:
    incidente = Incidente(id=1, titulo="Respuesta lenta", severidad=Severidad.MEDIA, abierto_en=ABIERTO_EN)
    assert incidente.estado == "abierto"


def test_con_fecha_de_cierre_esta_cerrado() -> None:
    incidente = Incidente(
        id=1,
        titulo="Respuesta lenta",
        severidad=Severidad.MEDIA,
        abierto_en=ABIERTO_EN,
        cerrado_en=datetime(2026, 12, 2, 15, 0),
    )
    assert incidente.estado == "cerrado"


def test_la_severidad_solo_admite_baja_media_o_alta() -> None:
    with pytest.raises(ValidationError):
        Incidente.model_validate(
            {"id": 1, "titulo": "Respuesta lenta", "severidad": "urgente", "abierto_en": ABIERTO_EN}
        )
