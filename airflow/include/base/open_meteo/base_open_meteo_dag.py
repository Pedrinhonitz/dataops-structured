from airflow.providers.standard.operators.empty import EmptyOperator
from airflow.providers.standard.operators.python import PythonOperator

from base.base.base_dag import BaseDag
from modules.open_meteo.base import OpenMeteoModule


class BaseOpenMeteoDag(BaseDag):
    def __init__(self, module: type[OpenMeteoModule], schedule: str = "@once", tags: list | None = None):
        if tags is None:
            tags = []
        mod = module()
        dag_id = mod.dag_name
        tag_list = ["open-meteo"] + tags
        super().__init__(
            dag_id=dag_id,
            description="Dag Open Meteo Weather",
            schedule=schedule,
            tags=tag_list,
            owner="Pedro",
        )
        self.module = mod

    def build(self):
        with self:
            start_task = EmptyOperator(task_id="start_task")

            extract_task = PythonOperator(
                task_id="extract_task",
                python_callable=self.module.extract,
            )

            transform_task = PythonOperator(
                task_id="transform_task",
                python_callable=self.module.transform,
            )

            load_task = PythonOperator(
                task_id="load_task",
                python_callable=self.module.load,
            )

            end_task = EmptyOperator(task_id="end_task")

            start_task >> extract_task >> transform_task >> load_task >> end_task

        return self
