#!/usr/bin/env python3
"""Function assesses a trained Keras model's performance on a given data"""


def evaluate_model(model, X, Y, verbose=0):
    """Evaluates a trained Keras model's performance on a given data"""
    loss, accuracy = model.evaluate(
        x=X,
        y=Y,
        verbose=verbose
    )
    return loss, accuracy
