#!/bin/bash
set -euo pipefail

echo "Criando conexões..."

airflow connections add open_meteo_weather_api \
  --conn-type http \
  --conn-host https://api.open-meteo.com

echo "Conexões criadas."
