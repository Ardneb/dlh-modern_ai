#!/usr/bin/env python3
"""Functions save and reload only the weights of a trained Keras model"""


def save_model_weights(model, filepath):
    """Saves the weights of a trained Keras model to a specified filepath"""
    model.save_weights(filepath)


def load_model_weights(model, filepath):
    """Loads the weights of a Keras model from a specified filepath"""
    model.load_weights(filepath)
