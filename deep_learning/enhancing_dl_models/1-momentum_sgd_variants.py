#!/usr/bin/env python3
"""
Function returns a configured SGD-based optimizer
based on the specified variant, including options
for momentum and Nesterov acceleration.
"""
from tensorflow import keras


def get_optimizer_SGD(name, lr, momentum=0.0, nesterov=False):
    """
    Returns a configured SGD-based optimizer based on the specified variant.
    """
    if name == 'SGD':
        return keras.optimizers.SGD(learning_rate=lr)
    elif name == 'SGD+Momentum':
        return keras.optimizers.SGD(learning_rate=lr, momentum=momentum)
    elif name == 'SGD+Momentum+Nesterov':
        return keras.optimizers.SGD(
            learning_rate=lr,
            momentum=momentum,
            nesterov=nesterov
            )
