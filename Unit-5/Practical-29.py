# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 5 Fundamentals of Machine Learning and AI Ethics
# Practical  : 29
# Title      : Calculate the accuracy of a classifier using a confusion matrix (TP, TN, FP, FN)
# Question   : Experiment 29: Write a Python program to calculate the accuracy of a classifier using a confusion matrix (True Positive, True Negative, False Positive, False Negative) and display the accuracy percentage.

actual    = [1,1,1,1,1,0,0,0,0,0,1,0,1,0,1]
predicted = [1,1,1,0,1,0,0,1,0,0,1,0,1,0,0]
pairs = list(zip(actual, predicted))
tp, tn = pairs.count((1,1)), pairs.count((0,0))
fp, fn = pairs.count((0,1)), pairs.count((1,0))
print("              Pred +  Pred -")
print(f"Actual +      TP={tp:<4} FN={fn}")
print(f"Actual -      FP={fp:<4} TN={tn}")
print(f"Accuracy = {(tp + tn) / len(pairs) * 100:.2f}%")
