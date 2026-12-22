# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 5 Fundamentals of Machine Learning and AI Ethics
# Practical  : 30
# Title      : Implement a rule-based/distance-based classifier for loan approval and evaluate it with precision, recall, and F1-score
# Question   : Experiment 30: Write a Python program to implement a simple distance-based or rule-based classification algorithm for a Loan Approval system and evaluate it using precision, recall, and F1-score.

# (income in thousands, credit score, actual decision: 1 = approve)
data = [(50,750,1), (20,580,0), (80,800,1), (35,690,1), (25,720,0), (60,640,0),
        (45,710,1), (30,600,0), (90,620,1), (28,705,1), (55,660,0), (40,655,1)]

def approve(income, score):
    return int((score >= 700 and income >= 30) or (score >= 650 and income >= 35))

tp = sum(approve(i, s) and a for i, s, a in data)
fp = sum(approve(i, s) and not a for i, s, a in data)
fn = sum(not approve(i, s) and a for i, s, a in data)
precision, recall = tp / (tp + fp), tp / (tp + fn)
for i, s, a in data:
    print(f"income={i}k score={s} predicted={'Approve' if approve(i, s) else 'Reject'}")
print(f"\nPrecision = {precision:.3f}\nRecall    = {recall:.3f}")
print(f"F1-score  = {2 * precision * recall / (precision + recall):.3f}")
