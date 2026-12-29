#!/usr/bin/env python3
"""
Function creates a shallow neural network
with a single hidden layer to perform multi-class
classification, without using the Sequential class
"""
from tensorflow import keras


def build_model(input_dim, neuros_h):
    """Builds a shallow neural network model with a single hidden layer"""
    inputs = keras.Input(shape=(input_dim,))
    hidden = keras.layers.Dense(neuros_h, activation="sigmoid")(inputs)
    outputs = keras.layers.Dense(10, activation="softmax")(hidden)

    model = keras.Model(inputs=inputs, outputs=outputs)

    return model
