#!/usr/bin/env python3
"""
Function creates a linear regression model using Scikit-learn,
which uses ordinary least squares to fit a linear model to the data
"""
from sklearn import linear_model


def Linear_Regression():
    """Creates and returns an untrained LinearRegression model"""
    model = linear_model.LinearRegression()
    return model
