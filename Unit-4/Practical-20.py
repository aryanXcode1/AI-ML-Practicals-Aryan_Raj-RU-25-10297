# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 4 Reasoning Under Uncertainty and Game Playing
# Practical  : 20
# Title      : Implement a Bayesian Network (e.g., Burglary-Alarm problem) to compute joint probabilities
# Question   : Experiment 20: Write a Python program (using probability tables or a library such as pgmpy) to implement a simple Bayesian Network (e.g., the Burglary-Alarm problem) and compute joint and posterior probabilities.

from itertools import product
P_B, P_E = 0.001, 0.002
P_A = {(True, True): 0.95, (True, False): 0.94, (False, True): 0.29, (False, False): 0.001}
P_J = {True: 0.90, False: 0.05}
P_M = {True: 0.70, False: 0.01}

def pr(p, v): return p if v else 1 - p

def joint(b, e, a, j, m):
    return pr(P_B, b) * pr(P_E, e) * pr(P_A[b, e], a) * pr(P_J[a], j) * pr(P_M[a], m)

print(f"P(J, M, A, not B, not E) = {joint(False, False, True, True, True):.6f}")
num = sum(joint(True, e, a, True, True) for e, a in product([True, False], repeat=2))
den = sum(joint(b, e, a, True, True) for b, e, a in product([True, False], repeat=3))
print(f"P(Burglary | John calls, Mary calls) = {num / den:.4f}")
