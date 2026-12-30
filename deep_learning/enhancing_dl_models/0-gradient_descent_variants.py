#!/usr/bin/env python3
"""
Function returns a configured gradient descent optimizer and
the appropriate batch size based on the selected gradient descent variant
"""
from tensorflow import keras


def train_with_gradient_descent_variant(
        variant,
        learning_rate,
        x_train,
        batch_size
        ):
    """
    Returns a configured gradient descent optimizer
    and the appropriate batch size based on the
    selected gradient descent variant.
    """
    optimizer = keras.optimizers.SGD(learning_rate=learning_rate)

    if variant == 'batch':
        bs = len(x_train)
    elif variant == 'stochastic':
        bs = 1  # Single sample per update
    elif variant == 'mini-batch':
        bs = batch_size

    return optimizer, bs
