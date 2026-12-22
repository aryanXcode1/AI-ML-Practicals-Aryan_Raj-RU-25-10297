# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 5 Fundamentals of Machine Learning and AI Ethics
# Practical  : 27
# Title      : Predict examination outcomes using attendance and internal assessment data
# Question   : Experiment 27: Write a Python program for Student Exam Performance Prediction using attendance and internal assessment scores (rule-based or simple classifier).

# (attendance %, internal marks out of 30, result)
train = [(90,27,"Pass"), (85,22,"Pass"), (78,20,"Pass"), (95,29,"Pass"), (70,18,"Pass"),
         (45,8,"Fail"), (55,10,"Fail"), (60,9,"Fail"), (40,15,"Fail"), (65,7,"Fail")]

def predict(att, marks, k=3):
    near = sorted(train, key=lambda r: ((r[0]-att)/100)**2 + ((r[1]-marks)/30)**2)[:k]
    votes = [r[2] for r in near]
    return max(set(votes), key=votes.count)

for name, a, m in [("Aryan", 88, 25), ("Student B", 50, 9), ("Student C", 72, 19)]:
    print(f"{name}: attendance={a}%, internal={m}/30 -> predicted {predict(a, m)}")
