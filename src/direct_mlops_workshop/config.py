ENV = "dev"
CATALOG = f"{ENV}_ml"
SCHEMA = "diabetes_prediction"


RAW_URL = "https://www4.stat.ncsu.edu/~boos/var.select/diabetes.tab.txt"

RAW_DATA_TABLE = f"{CATALOG}.{SCHEMA}.diabetes"
TRAIN_DATA_TABLE = f"{CATALOG}.{SCHEMA}.train_data"
TEST_DATA_TABLE = f"{CATALOG}.{SCHEMA}.test_data"

TEST_SIZE = 0.2
TRAIN_SIZE = 1 - TEST_SIZE
RANDOM_STATE = 42


FEATURES = ['AGE', 'SEX', 'BMI', 'BP', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6']
TARGET = "Y"


MLFLOW_EXPERIMENT_FOLDER = "/Shared/mlflow_experiments"
MLFLOW_EXPERIMENT_NAME = "diabetes_regression_train_job"
MLFLOW_EXPERIMENT_NAME_FULL = f"{MLFLOW_EXPERIMENT_FOLDER}/{MLFLOW_EXPERIMENT_NAME}"

MODEL_NAME = "diabetes_elasticnet_stdscaled"
REGISTRED_MODEL_NAME = f"{CATALOG}.{SCHEMA}.diabetes_regression_model_train_job"

LATEST_MODEL_ALIAS = "latest-model"
CHAMPION_MODEL_ALIAS = "champion"


SERVING_ENDPOINT_NAME = "diabetes-regression-model-endpoint-train-job"
SERVING_ENDPOINT_WORKLOAD_SIZE = "Small"
SERVING_ENDPOINT_SCALE_TO_ZERO = True

BATCH_PREDICTIONS_TABLE = f"{CATALOG}.{SCHEMA}.batch_predictions"
