#!/usr/bin/env python3
"""
Function computes common evaluation metrics
forregression tasks using Scikit-learn.
"""
from sklearn import metrics
import numpy as np


def evaluation_metrics_for_regression(y_true, y_pred):
    """
    Computes common evaluation metrics for regression tasks
    using Scikit-learn.
    """

    # Mean Squared Error (MSE)
    mse = metrics.mean_squared_error(y_true, y_pred)

    # Root Mean Squared Error (RMSE)
    rmse = np.sqrt(mse)

    # Mean Absolute Error (MAE)
    mae = metrics.mean_absolute_error(y_true, y_pred)

    # R-squared (R2; Coefficient of Determination)
    r2 = metrics.r2_score(y_true, y_pred)

    return mse, rmse, mae, r2
