ENV = "dev"
CATALOG = f"{ENV}_ml"
SCHEMA = "diabetes_prediction"


FEATURES = ['AGE', 'SEX', 'BMI', 'BP', 'S1', 'S2', 'S3', 'S4', 'S5', 'S6']
TARGET = "Y"


SCHEMA_CARS = "cars_insurance"
RAW_CARS_TABLE = f"{CATALOG}.{SCHEMA_CARS}.raw_cars"
RAW_CARS_LABELS_TABLE = f"{RAW_CARS_TABLE}_labels"
CAR_FEATURES_TABLE = f"{CATALOG}.{SCHEMA_CARS}.car_features"
FEATURE_STORE_CARS_FEATURE_TABLE = f"{CATALOG}.{SCHEMA_CARS}.ft_cars_features"
ONLINE_TABLE_CARS_FEATURE_TABLE = f"{CATALOG}.{SCHEMA_CARS}.online_cars_features"

FEATURE_STORE_MODEL_NAME = f"{CATALOG}.{SCHEMA_CARS}.car_insurance_model"
FEATURE_COLS = [
            "engine_power_kw",
            "annual_km",
            "claims_last_3y",
            "theft_rate_region",
            "traffic_incident_rate_region",
            "model_year"
        ]
