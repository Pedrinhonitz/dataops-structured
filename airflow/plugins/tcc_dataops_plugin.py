"""Plugin Airflow: registra hooks custom (extensões da plataforma)."""
from __future__ import annotations

from airflow.plugins_manager import AirflowPlugin

from hooks.open_meteo.open_meteo_hook import OpenMeteoHook


class TccDataopsPlugin(AirflowPlugin):
    name = "tcc_dataops"
    hooks = [OpenMeteoHook]
