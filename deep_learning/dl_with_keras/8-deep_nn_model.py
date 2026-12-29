#!/usr/bin/env python3
"""
Function creates a deep neural network
to perform multi-class classification
"""
from tensorflow import keras


def build_deep_model(input_dim, hidden_layers):
    """
    Function creates a deep neural network
    to perform multi-class classification
    """
    model = keras.Sequential()

    model.add(keras.layers.Input(shape=(input_dim,)))

    for unit in hidden_layers:
        model.add(keras.layers.Dense(units=unit, activation="relu"))

    model.add(keras.layers.Dense(10, activation="softmax"))

    return model
