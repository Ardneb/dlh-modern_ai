#!/usr/bin/env python3
"""
Function creates a shallow neural network with a
single hidden layer to perform multi-class
classification using the Sequential class
"""
from tensorflow import keras


def build_model(input_dim, neuros_h):
    """Builds a shallow neural network model with a single hidden layer"""
    model = keras.Sequential()
    model.add(keras.layers.Dense(
        neuros_h,
        activation="sigmoid",
        input_dim=input_dim
    ))
    model.add(keras.layers.Dense(10, activation="softmax"))

    return model
