# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 5 Fundamentals of Machine Learning and AI Ethics
# Practical  : 25
# Title      : Develop a simple Naive Bayes classifier for a small dataset
# Question   : Experiment 25: Write a Python program (using scikit-learn or NumPy) to compute probabilities using the Naive Bayes Classification approach for a small dataset.

import numpy as np
# columns: outlook (0 sunny, 1 overcast, 2 rainy), windy (0/1); label: play (0 no, 1 yes)
X = np.array([[0,0],[0,1],[1,0],[2,0],[2,0],[2,1],[1,1],[0,0],[0,0],[2,0],[0,1],[1,1],[1,0],[2,1]])
y = np.array([0,0,1,1,1,0,1,0,1,1,1,1,1,0])
n_values = [3, 2]

def predict(sample):
    scores = []
    for c in (0, 1):
        rows = X[y == c]
        p = len(rows) / len(X)
        for f, v in enumerate(sample):
            p *= (np.sum(rows[:, f] == v) + 1) / (len(rows) + n_values[f])
        scores.append(p)
    return np.array(scores) / sum(scores)

for sample in [(0, 1), (1, 0)]:
    p = predict(sample)
    print(f"outlook={sample[0]} windy={sample[1]}: P(no)={p[0]:.3f} P(yes)={p[1]:.3f}"
          f" -> play = {'yes' if p[1] > p[0] else 'no'}")
