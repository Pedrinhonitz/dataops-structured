"""Smoke test sem subir Airflow: garante que include e plugins compilam."""
from __future__ import annotations

import py_compile
from pathlib import Path


def test_airflow_python_compiles() -> None:
    root = Path(__file__).resolve().parents[1]
    for sub in ("include", "plugins"):
        folder = root / "airflow" / sub
        for path in sorted(folder.rglob("*.py")):
            py_compile.compile(str(path), doraise=True)
