# Exemplo comentado (referência histórica). DAGs ativos: open_meteo_dag.py
#
# from airflow import DAG
# from airflow.operators.python import PythonOperator
# from datetime import datetime
# import requests
# import json
# import os
#
# def extract_weather():
#     url = "https://api.open-meteo.com/v1/forecast"
#     params = {
#         "latitude": -27.1,
#         "longitude": -52.6,
#         "current_weather": True
#     }
#     response = requests.get(url, params=params)
#     data = response.json()
#     weather = data.get("current_weather", {})
#     os.makedirs("/opt/airflow/data", exist_ok=True)
#     with open("/opt/airflow/data/weather.json", "w") as f:
#         json.dump(weather, f, indent=4)
#     print("Dados salvos:", weather)
#
# default_args = {"owner": "airflow", "start_date": datetime(2024, 1, 1), "retries": 1}
#
# with DAG(
#     dag_id="weather_pipeline",
#     description="Clima em Chapecó - coleta via API Open-Meteo",
#     tags=["clima", "api", "chapeco"],
#     default_args=default_args,
#     schedule="@hourly",
#     catchup=False
# ) as dag:
#     extract_task = PythonOperator(
#         task_id="extract_weather_data",
#         python_callable=extract_weather
#     )
#     extract_task
