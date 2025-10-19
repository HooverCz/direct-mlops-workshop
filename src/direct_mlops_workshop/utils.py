import os
import re

import mlflow
from databricks.sdk import WorkspaceClient
from pyspark.dbutils import DBUtils
from pyspark.sql import SparkSession
from datetime import datetime


def is_databricks_runtime() -> bool:
    """Check if the runtime is Databricks."""
    return os.getenv("DATABRICKS_RUNTIME_VERSION") is not None


def check_local_env_variables():
    """Check if the environment variables are set."""
    from dotenv import load_dotenv
    load_dotenv()
    env_vars: list[str] = [
        "DATABRICKS_HOST",
        "DATABRICKS_TOKEN",
        "DATABRICKS_CLUSTER_ID",
    ]
    if not all(os.getenv(var) for var in env_vars):
        raise ValueError("DATABRICKS_HOST, DATABRICKS_TOKEN, and DATABRICKS_CLUSTER_ID must be set")



def set_spark_remote_env_variable():
    """Set the Spark remote environment variable (required for some mlflow operations when connecting to Databricks from local machine)."""
    check_local_env_variables()
    host  = os.getenv("DATABRICKS_HOST", "").strip()
    token = os.getenv("DATABRICKS_TOKEN", "").strip()
    cluster_id = os.getenv("DATABRICKS_CLUSTER_ID", "").strip()

    host_no_scheme = re.sub(r"^https?://", "", host).rstrip("/")

    remote = (
            f"sc://{host_no_scheme}:443/"
            f";token={token}"
            f";use_ssl=true"
            f";user_id=token"
            f";x-databricks-cluster-id={cluster_id}"
        )

    os.environ["SPARK_REMOTE"] = remote


def get_spark() -> SparkSession:
    """Return a SparkSession, connecting remotely if not running in Databricks."""
    if is_databricks_runtime():
        spark = SparkSession.builder.getOrCreate()
    else:
        from databricks.connect import DatabricksSession

        check_local_env_variables()
        set_spark_remote_env_variable()

        spark = DatabricksSession.builder.remote(
            host=os.getenv("DATABRICKS_HOST"),
            token=os.getenv("DATABRICKS_TOKEN"),
            cluster_id=os.getenv("DATABRICKS_CLUSTER_ID"),
        ).getOrCreate()
    return spark

### Utility functions
def get_dbutils(spark: SparkSession = get_spark()) -> DBUtils:
    """Return a SparkSession, connecting remotely if not running in Databricks."""
    if is_databricks_runtime():
        dbutils = DBUtils(spark)
    else:
        from databricks.sdk import WorkspaceClient

        check_local_env_variables()
        dbutils = WorkspaceClient(
            host=os.getenv("DATABRICKS_HOST"),
            token=os.getenv("DATABRICKS_TOKEN"),
            cluster_id=os.getenv("DATABRICKS_CLUSTER_ID"),
        ).dbutils
    return dbutils

def set_mlflow_tracking():
    """Set the mlflow tracking and registry URIs to databricks. Uses DATABRICKS_HOST, DATABRICKS_TOKEN env variables to determine the Databricks workspace."""
    mlflow.set_tracking_uri("databricks")
    mlflow.set_registry_uri("databricks-uc")


def set_mlflow_tracking_and_experiment(experiment_folder: str, experiment_name: str):
    """Set the mlflow tracking and registry URIs to databricks and create the experiment folder in the Databricks workspace."""
    # Create folder in databricks workspace (if not already exists)
    if not is_databricks_runtime():
        set_spark_remote_env_variable()
    ws = WorkspaceClient()
    ws.workspace.mkdirs(experiment_folder)

    # Set tracking and registry URIs to databricks
    set_mlflow_tracking()

    # Set experiment in mlflow for logging
    mlflow.set_experiment(f"{experiment_folder}/{experiment_name}")


def get_current_timestamp() -> str:
    return datetime.now().strftime("%Y-%m-%d_%H:%M:%S")
