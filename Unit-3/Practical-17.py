# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 3 Knowledge Representation and Reasoning
# Practical  : 17
# Title      : Create a Legal Eligibility Checker using rule-based reasoning
# Question   : Experiment 17: Write a Python program for a Legal Eligibility Checker that determines voting, driving, or employment eligibility using rule-based reasoning.

def check(age, citizen, has_licence_test, qualification):
    return {"Voting": age >= 18 and citizen,
            "Driving": age >= 18 and has_licence_test,
            "Employment": age >= 18 and qualification in ("12th", "graduate")}

people = [("Aryan", 20, True, True, "12th"),
          ("Riya", 16, True, False, "10th"),
          ("John", 30, False, True, "graduate")]
for name, *info in people:
    print(f"\n{name} (age {info[0]}):")
    for item, ok in check(*info).items():
        print(f"  {item}: {'Eligible' if ok else 'Not eligible'}")
print("\nNote: simplified rules for learning only, not legal advice.")
