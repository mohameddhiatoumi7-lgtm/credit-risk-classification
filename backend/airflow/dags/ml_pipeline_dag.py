from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta

# Chemin absolu dans le conteneur
BACKEND_DIR = "/opt/airflow/backend/ml_pipeline"


default_args = {
    "owner": "airflow",
    "depends_on_past": False,
    "email": ["admin@example.com"],
    "email_on_failure": False,
    "email_on_retry": False,
    "retries": 1,
    "retry_delay": timedelta(minutes=5),
}

with DAG(
    dag_id="ml_pipeline_dag",
    default_args=default_args,
    description="DAG pour réentrainer et évaluer le modèle ML",
    schedule="0 0 * * *",  # syntaxe moderne
    start_date=datetime(2025, 9, 11),
    catchup=False,
    tags=["ml", "training"],
) as dag:

    train_model = BashOperator(
        task_id="train_model",
        bash_command=f"python {BACKEND_DIR}/model_pipeline.py",
    )

    evaluate_model = BashOperator(
        task_id="evaluate_model",
        bash_command=(
            f"python -c 'from ml_pipeline import model_pipeline; "
            f"model_pipeline.evaluate_model()'"
        ),
    )

    train_model >> evaluate_model
