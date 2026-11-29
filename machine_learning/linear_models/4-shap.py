#!/usr/bin/env python3
"""
Function helps generate model explanations using the SHAP library
"""
import shap


def get_shap_explainer_and_values(model, X_train, X_test):
    """
    Generates SHAP explainer and SHAP values for the given model and data.
    """
    # Initialize the SHAP Explainer
    explainer = shap.Explainer(model, X_train)

    # Compute SHAP values for the test instances
    shap_values = explainer(X_test)

    return explainer, shap_values
