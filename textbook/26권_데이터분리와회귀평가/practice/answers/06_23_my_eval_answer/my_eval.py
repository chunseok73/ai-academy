# 26권 · 6 실습 23 해답 예: 데이터 분리와 회귀 평가 지표
import numpy as np
from sklearn.model_selection import train_test_split


def split(X, y):
    return train_test_split(X, y, test_size=0.2, random_state=42)


def scores(y_true, y_pred):
    err = np.asarray(y_pred) - np.asarray(y_true)
    mse = np.mean(err ** 2)
    return {
        "mae": np.mean(np.abs(err)),
        "mse": mse,
        "rmse": np.sqrt(mse),
        "r2": 1 - np.sum(err ** 2) / np.sum((y_true - np.mean(y_true)) ** 2),
    }
