from typing import Any
from sklearn.pipeline import Pipeline

import numpy as np
import pandas as pd
import mlflow


class SklearnWithMetaWrapper(mlflow.pyfunc.PythonModel):
    """Wraps a fitted sklearn model to enrich predictions with model metadata.

    Returns a DataFrame with columns: prediction, model_name, model_version.
    """

    def __init__(self, fitted_model: Pipeline, features: list[str]):
        self.fitted_model: Pipeline = fitted_model
        self.features: list[str] = features


    def predict(self, context, model_input: pd.DataFrame, params: dict[str, Any] | None = None) -> pd.DataFrame:
        params = params or {}
        model_version = params.get("model_version")

        X = model_input[self.features]
        preds = self.fitted_model.predict(X)

        return pd.DataFrame(
            {
                "prediction": np.asarray(preds),
                "model_version": model_version,
            },
            index=X.index,
        )
