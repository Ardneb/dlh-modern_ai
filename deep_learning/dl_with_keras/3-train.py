#!/usr/bin/env python3
"""Function trains a Keras model"""
from tensorflow import keras


def train_model(model, X, Y, epochs, verbose=1):
    """Trains a Keras model"""
    model.fit(x=X,  y=Y, epochs=epochs, verbose=verbose)
