#!/usr/bin/env python3
"""
Function creates a logistic regression model using Scikit-learn,
which performs binary classification by fitting a logistic function
"""
from sklearn import linear_model


def Logistic_Regression_Model(random_state):
    """
    Returns a logistic regression model with the specified random state
    """
    model = linear_model.LogisticRegression(random_state=random_state)
    return model
