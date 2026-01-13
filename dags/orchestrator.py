import sys
import os
from datetime import datetime, timedelta
folder_path = os.path.join(os.path.dirname(__file__), 'api-requests')
sys.path.append(folder_path)

from airflow import DAG
from airflow.operators.python import PythonOperator
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount

def safe_main_callable():
    print("Starting the record insertion...")
    from insert_records import main
    return main()

default_args = {
    'description' : 'A DAG to orchestrate data for weather project.',
    'start_date' : datetime(2026, 1, 9),
    'catchup': False,
}


dag = DAG(
    dag_id = 'weather-api-orchestrator',
    default_args = default_args,
    schedule=timedelta(hours=7),
    max_active_runs=1,
    catchup=False
)



with dag:
    task1 = PythonOperator(
        task_id = 'ingest_data_task',
        python_callable = safe_main_callable
    )

    task2 = DockerOperator(
        task_id = 'transform_data_task',
        image='ghcr.io/dbt-labs/dbt-postgres:1.5.0',
        command='run --profiles-dir /root/.dbt',
        working_dir='/usr/app',
        mounts=[
            Mount(source='/Users/angelinauesato/Documents/repos/weather_project/dbt/my_project',
                  target='/usr/app',
                  type='bind'),
            Mount(
                source='/Users/angelinauesato/Documents/repos/weather_project/dbt/my_project/profiles.yml',
                target='/root/.dbt/profiles.yml',
                type='bind'
            ),
        ],
        network_mode='weather_project_default',
        docker_url='unix://var/run/docker.sock',
        auto_remove='success',
        mount_tmp_dir=False
    )

    task1 >> task2