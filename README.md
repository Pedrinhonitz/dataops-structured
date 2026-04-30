# DataOps — Apache Airflow

Stack equivalente ao módulo monolítico `monolitico/apache-airflow`, reorganizada para **DataOps**: separação entre **extensões Airflow** (`plugins/`) e **código de domínio / fábricas de DAG** (`include/`), imagem Docker com dependências fixadas e validação na esteira.

## Layout

| Caminho | Função |
|--------|--------|
| `docker/Dockerfile` | Estende `apache/airflow:3.1.8` e instala `requirements.txt`. |
| `docker-compose.yaml` | Celery + Postgres + Redis (padrão upstream), volumes apontando para `airflow/`. |
| `airflow/dags/` | Definições de DAG (apenas orquestração). |
| `airflow/include/` | Biblioteca de projeto: `modules/` (negócio), `base/` (templates de DAG). `PYTHONPATH=/opt/airflow/include` no compose. |
| `airflow/plugins/` | Extensões Airflow: hooks reutilizáveis (`hooks/…`) e `tcc_dataops_plugin.py` (`AirflowPlugin`). O diretório `plugins` entra no `sys.path` automaticamente. |
| `airflow/config/` | `airflow.cfg` versionado (sobrescrito por variáveis de ambiente quando aplicável). |
| `airflow/logs/` | Logs em runtime (ignorados no Git). |
| `scripts/` | Automação auxiliar, ex.: `connections.sh`. |
| `tests/` | Validação leve antes da esteira (`make validate`). |

## Uso rápido

1. Copie variáveis de ambiente: `cp .env.example .env` e ajuste.
2. `make up` (na raiz desta pasta).
3. Conexões HTTP (uma vez, ex. via `airflow-cli` profile ou `docker compose run`): ver `scripts/connections.sh`.
4. DAGs novas nascem **pausadas** (`DAGS_ARE_PAUSED_AT_CREATION`); na UI, mostre DAGs pausadas ou active-as. Após alterar ficheiros em `dags/`, o processador atualiza em segundos; se não vir mudanças, `docker compose restart airflow-dag-processor airflow-scheduler`.

## CI / qualidade

- `ci/validate.sh` — compila todos os `.py` em `airflow/include` e `airflow/plugins` (stdlib apenas).
- `make validate` — roda o script acima e, se `pytest` estiver no PATH, também `tests/`.
- Na esteira: `bash ci/validate.sh` e, após build da imagem, `airflow dags list` (ou testes com DagBag).

## Origem

Migrado e corrigido a partir de `tcc/src/monolitico/apache-airflow` (parâmetro `schedule` nos factories, `tags` na DAG base, `longitude` nas cidades, operadores compatíveis com Airflow 3).
