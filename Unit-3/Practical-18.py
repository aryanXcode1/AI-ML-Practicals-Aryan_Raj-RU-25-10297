# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 3 Knowledge Representation and Reasoning
# Practical  : 18
# Title      : Build a rule-based Expert System for Fault Diagnosis using IF-THEN production rules
# Question   : Experiment 18: Write a Python program to build a rule-based Expert System for Fault Diagnosis (e.g., car trouble) using IF-THEN production rules.

RULES = [({"engine_not_cranking", "lights_dim"}, "Battery is weak or dead"),
         ({"engine_cranks", "no_start", "fuel_gauge_empty"}, "Out of fuel"),
         ({"engine_cranks", "no_start", "fuel_ok"}, "Spark plug or ignition fault"),
         ({"temperature_high", "coolant_low"}, "Cooling system leak"),
         ({"brake_noise"}, "Brake pads are worn")]

def diagnose(symptoms):
    return [fault for cond, fault in RULES if cond <= symptoms] or ["Unknown fault: visit a mechanic"]

for case in [{"engine_not_cranking", "lights_dim"},
             {"engine_cranks", "no_start", "fuel_ok"},
             {"temperature_high", "coolant_low", "brake_noise"}]:
    print("Symptoms:", sorted(case))
    print("Diagnosis:", ", ".join(diagnose(case)), "\n")
