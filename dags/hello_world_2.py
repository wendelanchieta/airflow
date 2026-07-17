from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
from datetime import datetime

with DAG(
    dag_id='print_hello_2',
    start_date=datetime(2026, 1, 1),
    schedule='@daily',
    catchup=False,
    tags=["teste2","hello"]
) as dag:

    tarefa_inicial = EmptyOperator(task_id='tarefa_teste')