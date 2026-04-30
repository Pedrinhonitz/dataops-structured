from copy import deepcopy
from datetime import datetime

from airflow import DAG


class BaseDag(DAG):
    _default_args_template = {
        "start_date": datetime(2024, 1, 1),
        "retries": 1,
    }

    def __init__(
        self,
        dag_id: str,
        description: str,
        schedule: str,
        tags: list | None = None,
        catchup: bool = False,
        owner: str = "Airflow",
    ) -> None:
        if tags is None:
            tags = []
        default_args = deepcopy(self._default_args_template)
        default_args["owner"] = owner
        super().__init__(
            dag_id=dag_id,
            description=description,
            tags=tags,
            default_args=default_args,
            schedule=schedule,
            catchup=catchup,
        )

    def build(self):
        raise NotImplementedError
