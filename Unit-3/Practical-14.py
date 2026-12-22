# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 3 Knowledge Representation and Reasoning
# Practical  : 14
# Title      : Recommend elective courses based on student interests and skills
# Question   : Experiment 14: Write a Python program for a University Course Advisory system that recommends elective courses based on student interests.

COURSES = {"Machine Learning": {"ai", "maths", "python"},
           "Web Development": {"web", "design", "javascript"},
           "Cyber Security": {"networks", "security", "linux"},
           "Data Science": {"data", "maths", "python"},
           "Cloud Computing": {"networks", "linux", "cloud"}}

def recommend(interests):
    scores = [(len(tags & interests), c) for c, tags in COURSES.items()]
    return [(c, n) for n, c in sorted(scores, key=lambda x: (-x[0], x[1])) if n]

for student, interests in {"Aryan": {"ai", "python", "maths"}, "Priya": {"web", "design"}}.items():
    print(f"\n{student}'s interests: {sorted(interests)}")
    for course, n in recommend(interests):
        print(f"  Recommended: {course} (matches {n})")
