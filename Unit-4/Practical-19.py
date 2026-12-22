# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 4 Reasoning Under Uncertainty and Game Playing
# Practical  : 19
# Title      : Calculate conditional and posterior probabilities using Bayes' Theorem for a diagnostic scenario
# Question   : Experiment 19: Write a Python program to calculate conditional and posterior probabilities using Bayes' Theorem for a given diagnostic scenario.

p_d = 0.01            # P(Disease)
sens = 0.95           # P(Positive | Disease)
spec = 0.90           # P(Negative | No disease)
p_pos = sens * p_d + (1 - spec) * (1 - p_d)
print(f"P(Positive)              = {p_pos:.4f}")
print(f"P(Disease | Positive)    = {sens * p_d / p_pos:.4f}")
print(f"P(No disease | Positive) = {(1 - spec) * (1 - p_d) / p_pos:.4f}")
print(f"P(Disease | Negative)    = {(1 - sens) * p_d / (1 - p_pos):.5f}")
