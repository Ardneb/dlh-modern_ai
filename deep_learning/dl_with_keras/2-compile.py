#!/usr/bin/env python3
"""Funtion configures the keras model for training"""
from tensorflow import keras


def compile_model(model, learning_rate=0.01):
    """Compiles the keras model for training"""
    optimizer = keras.optimizers.SGD(learning_rate=learning_rate)
    model.compile(
        optimizer=optimizer,
        loss="categorical_crossentropy",
        metrics=["accuracy"]
    )
