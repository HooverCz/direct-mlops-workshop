import matplotlib.pyplot as plt
import pandas as pd
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def get_regression_metrics(y_true: pd.Series, y_pred: pd.Series, split_name: str) -> dict[str, float]:
    rmse: float = mean_squared_error(y_true, y_pred)
    mae: float  = mean_absolute_error(y_true, y_pred)
    r2: float   = r2_score(y_true, y_pred)
    return {
        f"{split_name}_rmse": rmse,
        f"{split_name}_mae": mae,
        f"{split_name}_r2": r2
    }

def get_regression_plots(y_true: pd.Series, y_pred: pd.Series, split_name: str, show: bool = False) -> tuple[plt.Figure, plt.Figure]:
    # 1) Predicted vs Actual
    with plt.ioff():
        fig1, ax1 = plt.subplots()
        ax1.scatter(y_true, y_pred)
        ax1.set_xlabel("Actual")
        ax1.set_ylabel("Predicted")
        ax1.set_title(f"Predicted vs Actual ({split_name})")

        # 2) Residuals
        residuals = y_true - y_pred
        fig2, ax2 = plt.subplots()
        ax2.scatter(y_pred, residuals)
        ax2.axhline(0, color="red", linestyle="--")
        ax2.set_xlabel("Predicted")
        ax2.set_ylabel("Residuals (y_true - y_pred)")
        ax2.set_title(f"Residuals Plot ({split_name})")

    if not show:
        plt.close(fig1)
        plt.close(fig2)

    return fig1, fig2
