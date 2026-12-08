"""Pruebas del comando ``cargar-datos-ejemplo``."""

from __future__ import annotations

import sys
from pathlib import Path

import pytest

from indicadores_agente import cargar_datos


@pytest.fixture(autouse=True)
def base_en_archivo(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SQLALCHEMY_DATABASE_URL", f"sqlite+aiosqlite:///{tmp_path / 'comando.db'}")


def _ejecutar(monkeypatch: pytest.MonkeyPatch, *argumentos: str) -> None:
    monkeypatch.setattr(sys, "argv", ["cargar-datos-ejemplo", *argumentos])
    cargar_datos.main()


def test_carga_y_cuenta_lo_que_dejo(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    _ejecutar(monkeypatch)

    salida = capsys.readouterr().out
    assert "Datos de EJEMPLO cargados" in salida
    assert "265 conversaciones, 67 citas y 5 incidentes" in salida


def test_la_segunda_vez_avisa_y_no_toca_la_base(
    monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]
) -> None:
    _ejecutar(monkeypatch)
    capsys.readouterr()

    _ejecutar(monkeypatch)

    assert "ya tiene datos" in capsys.readouterr().out


def test_con_reiniciar_vuelve_a_cargar(monkeypatch: pytest.MonkeyPatch, capsys: pytest.CaptureFixture[str]) -> None:
    _ejecutar(monkeypatch)
    capsys.readouterr()

    _ejecutar(monkeypatch, "--reiniciar")

    assert "Datos de EJEMPLO cargados" in capsys.readouterr().out
