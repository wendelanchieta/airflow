from airflow import DAG
from airflow.providers.standard.operators.empty import EmptyOperator
from datetime import datetime

dag = DAG(
    dag_id="print_hello",
    start_date=datetime(2025,1,1),
    schedule="@daily",
    catchup=False,
    tags=["teste","hello"]
)

tarefa_inicial = EmptyOperator(
    task_id="inicio",
    dag=dag,
)