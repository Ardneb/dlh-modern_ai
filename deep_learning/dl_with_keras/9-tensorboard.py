#!/usr/bin/env python3
"""
Function logs a Keras model training metrics to TensorBoard
"""
from tensorflow import keras
import datetime


def log_to_tensorboard(log_dir, model, X, Y, epochs, verbose=1):
    """
    Logs training metrics and weight histograms to TensorBoard
    """
    timestamp = datetime.datetime.now().strftime("%Y%m%d-%H%M%S")
    path = f"{log_dir}/{timestamp}"
    tensorboard = keras.callbacks.TensorBoard(
        log_dir=path,
        histogram_freq=1
    )

    model.fit(
        x=X,
        y=Y,
        epochs=epochs,
        verbose=verbose,
        callbacks=[tensorboard],
    )
