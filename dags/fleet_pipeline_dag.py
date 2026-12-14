from datetime import datetime, timedelta
from airflow import DAG
from airflow.operators.bash import BashOperator

default_args = {
    'owner': 'data-engineering',
    'depends_on_past': False,
    'email_on_failure': False,
    'email_on_retry': False,
    'retries': 1,
    'retry_delay': timedelta(minutes=2),
    'start_date': datetime(2025, 1, 1),
}

with DAG(
    dag_id='fleet_intelligence_pipeline',
    default_args=default_args,
    description='End-to-end ELT pipeline: Excel/API -> Bronze -> Silver -> Gold',
    schedule_interval='@daily',
    catchup=False,
    tags=['fleet', 'dbt', 'elt'],
) as dag:

    
    ingest_task = BashOperator(
        task_id='ingest_to_bronze',
        bash_command='cd /opt/airflow && python scripts/ingest_bronze.py',
    )

    
    dbt_run_silver = BashOperator(
        task_id='dbt_run_silver',
        bash_command='cd /opt/airflow/dbt_project && dbt run --select silver --full-refresh',
    )

    
    dbt_test_silver = BashOperator(
        task_id='dbt_test_silver',
        bash_command='cd /opt/airflow/dbt_project && dbt test --select silver',
    )

    
    dbt_run_gold = BashOperator(
        task_id='dbt_run_gold',
        bash_command='cd /opt/airflow/dbt_project && dbt run --select gold --full-refresh',
    )

    
    dbt_test_gold = BashOperator(
        task_id='dbt_test_gold',
        bash_command='cd /opt/airflow/dbt_project && dbt test --select gold',
    )

    
    ingest_task >> dbt_run_silver >> dbt_test_silver >> dbt_run_gold >> dbt_test_gold