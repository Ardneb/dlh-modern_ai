#!/usr/bin/env python3
"""Function makes predictions on a given dataset using a trained Keras model"""
import tensorflow as tf


def predict(model, X, verbose=0):
    """Makes predictions on a given dataset using a trained Keras model"""
    probabilities = model.predict(X, verbose=verbose)
    predictions = probabilities.argmax(axis=1).tolist()
    return predictions
