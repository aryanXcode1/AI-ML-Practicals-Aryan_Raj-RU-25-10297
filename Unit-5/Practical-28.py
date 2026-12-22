# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 5 Fundamentals of Machine Learning and AI Ethics
# Practical  : 28
# Title      : Demonstrate the Bias-Variance tradeoff by testing a classifier with varying thresholds/constraints
# Question   : Experiment 28: Write a Python program to demonstrate the Bias-Variance tradeoff by testing a classifier with varying complexity/thresholds.

import numpy as np
rng = np.random.default_rng(1)

def make(n):
    x = rng.uniform(0, 1, n)
    y = (np.sin(2 * np.pi * x) + rng.normal(0, 0.6, n) > 0).astype(int)
    return x, y

xtr, ytr = make(60)
xte, yte = make(500)

def knn(k, xs):
    return np.array([int(ytr[np.argsort(abs(xtr - x))[:k]].mean() > 0.5) for x in xs])

print("k    train_acc  test_acc")
for k in [1, 3, 9, 21, 59]:
    print(f"{k:<4} {np.mean(knn(k, xtr) == ytr):<10.3f} {np.mean(knn(k, xte) == yte):.3f}")
print("\nSmall k: low bias, high variance (overfits). Very large k: high bias (underfits).")
