# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 5 Fundamentals of Machine Learning and AI Ethics
# Practical  : 26
# Title      : Apply Min-Max Scaling and Standardization techniques to numerical data
# Question   : Experiment 26: Write a Python program (using pandas/scikit-learn) to normalize numerical data using Min-Max Scaling and Standardization.

import pandas as pd
df = pd.DataFrame({"age": [18, 22, 25, 30, 45], "salary": [15000, 25000, 32000, 50000, 90000]})
minmax = (df - df.min()) / (df.max() - df.min())
standard = (df - df.mean()) / df.std(ddof=0)
print("Original data:\n", df)
print("\nMin-Max scaled (0 to 1):\n", minmax.round(3))
print("\nStandardized (mean 0, std 1):\n", standard.round(3))
