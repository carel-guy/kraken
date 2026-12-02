from datetime import datetime, timedelta

from airflow.providers.docker.operators.docker import DockerOperator
from airflow.sdk import DAG

# Image publiée par la CI du Lab 2 pour ce commit de main.
IMAGE = "ghcr.io/carel-guy/kraken-bootstrap:a1e19000761920c8701e5106b92cb645ef5758d4"

with DAG(
    dag_id="kraken_bootstrap",
    schedule="0 6 * * *",  # Tous les jours à 06:00 UTC.
    start_date=datetime(2026, 11, 1),
    catchup=False,
    default_args={"retries": 2, "retry_delay": timedelta(minutes=5)},
    tags=["kraken"],
):
    DockerOperator(
        task_id="run_job",
        image=IMAGE,
        execution_timeout=timedelta(minutes=30),
        mount_tmp_dir=False,
        auto_remove="success",
    )