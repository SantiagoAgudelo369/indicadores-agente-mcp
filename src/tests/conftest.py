"""Test fixtures for the generated project."""

from __future__ import annotations

import pytest


@pytest.fixture(autouse=True)
def sqlalchemy_env(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.setenv("SQLALCHEMY_DATABASE_URL", "sqlite+aiosqlite:///:memory:")
