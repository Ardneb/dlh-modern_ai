#!/usr/bin/env python3
"""
Function creates a Support Vector Machine (SVM) classifier
using Scikit-learn with the specified kernel
"""
from sklearn import svm


def get_SVM_model(name, random_state):
    """
    Returns a Support Vector Machine (SVM) classifier with the specified kernel
    and random state
    """
    model = svm.SVC(kernel=name, random_state=random_state)
    return model
