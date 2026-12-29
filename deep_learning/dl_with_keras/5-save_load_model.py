#!/usr/bin/env python3
"""Functions saving and reloading a Keras model,
including its architecture, weights, and optimizer state
"""
from tensorflow import keras


def save_model(model, filepath):
    """Saves a trained Keras model to a specified filepath"""
    model.save(filepath)


def load_model(filepath):
    """Loads a Keras model from a specified filepath"""
    return keras.models.load_model(filepath)
