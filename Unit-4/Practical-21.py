# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 4 Reasoning Under Uncertainty and Game Playing
# Practical  : 21
# Title      : Handle uncertain reasoning using confidence values and probability weights
# Question   : Experiment 21: Write a Python program to handle uncertain reasoning by assigning and calculating confidence factors/probability weights to rule-based outcomes.

# MYCIN-style certainty factors (all positive here)
RULES = [(["fever", "cough"], "flu", 0.8),
         (["body_ache"], "flu", 0.5),
         (["sneezing", "cough"], "cold", 0.6)]
evidence = {"fever": 0.9, "cough": 0.7, "body_ache": 0.6, "sneezing": 0.4}

results = {}
for conditions, outcome, rule_cf in RULES:
    cf = min(evidence.get(c, 0) for c in conditions) * rule_cf
    old = results.get(outcome, 0)
    results[outcome] = old + cf * (1 - old)
    print(f"Rule {conditions} -> {outcome}: CF = {cf:.2f}")
for outcome, cf in sorted(results.items(), key=lambda x: -x[1]):
    print(f"Combined certainty of {outcome}: {cf:.3f}")
