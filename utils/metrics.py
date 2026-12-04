"""Evaluation metrics used for reported forecasting results."""
import numpy as np


def mae(prediction, target):
    prediction, target = np.asarray(prediction), np.asarray(target)
    return float(np.mean(np.abs(prediction - target)))


def rmse(prediction, target):
    prediction, target = np.asarray(prediction), np.asarray(target)
    return float(np.sqrt(np.mean(np.square(prediction - target))))


def mape(prediction, target, epsilon=1e-5):
    prediction, target = np.asarray(prediction), np.asarray(target)
    denominator = np.maximum(np.abs(target), epsilon)
    return float(np.mean(np.abs(prediction - target) / denominator))

