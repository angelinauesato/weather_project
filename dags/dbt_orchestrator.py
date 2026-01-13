import sys
from datetime import datetime, timedelta
from airflow import DAG
from airflow.providers.docker.operators.docker import DockerOperator
from docker.types import Mount


default_args = {
    'description' : 'A DAG to orchestrate data for weather project.',
    'start_date' : datetime(2026, 1, 9),
    'catchup': False,
}


dag = DAG(
    dag_id = 'weather-dbt-orchestrator',
    default_args = default_args,
    schedule=timedelta(hours=7),
    max_active_runs=1,
    catchup=False
)



with dag:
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