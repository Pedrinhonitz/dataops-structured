"""DAGs Open-Meteo para Apache Airflow.

Com dag_discovery_safe_mode ativo, o ficheiro deve conter as substrings
"DAG" e "airflow" para o processador não ignorar este módulo.
"""

from airflow import DAG  # noqa: F401 — descoberta de DAGs (safe mode)

from base.open_meteo.base_open_meteo_dag import BaseOpenMeteoDag
from modules.open_meteo.open_meteo import (
    CerroLargoWeather,
    ChapecoWeather,
    ErechimWeather,
    LaranjeirasDOSulWeather,
    PassoFundoWeather,
    RealezaWeather,
)

dags = [
    BaseOpenMeteoDag(schedule="1 4 * * *", module=ChapecoWeather),
    BaseOpenMeteoDag(schedule="3 4 * * *", module=ErechimWeather),
    BaseOpenMeteoDag(schedule="5 4 * * *", module=CerroLargoWeather),
    BaseOpenMeteoDag(schedule="7 4 * * *", module=PassoFundoWeather),
    BaseOpenMeteoDag(schedule="9 4 * * *", module=RealezaWeather),
    BaseOpenMeteoDag(schedule="11 4 * * *", module=LaranjeirasDOSulWeather),
]

for dag in dags:
    globals()[dag.dag_id] = dag.build()
