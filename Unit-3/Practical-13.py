# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 3 Knowledge Representation and Reasoning
# Practical  : 13
# Title      : Represent the classic AI Blocks World Problem and check the validity of stacking states
# Question   : Experiment 13: Write a Python program to represent the classic AI Blocks World Problem and check the validity of stacking states (on, clear, on_table).

# state: block -> what it rests on ("table" or another block)
def on(s, a, b): return s.get(a) == b
def on_table(s, a): return s.get(a) == "table"
def clear(s, a): return a not in s.values()

def is_valid(s):
    below = [v for v in s.values() if v != "table"]
    if len(below) != len(set(below)):        # two blocks on one block
        return False
    for block in s:
        seen, cur = set(), block
        while cur != "table":
            if cur in seen or cur not in s:  # cycle or unknown block
                return False
            seen.add(cur)
            cur = s[cur]
    return True

states = {"Tower C-B-A": {"A": "table", "B": "A", "C": "B"},
          "Two blocks on A": {"A": "table", "B": "A", "C": "A"},
          "Cycle A-B": {"A": "B", "B": "A", "C": "table"}}
for name, s in states.items():
    print(f"{name}: {'VALID' if is_valid(s) else 'INVALID'}")
s = states["Tower C-B-A"]
print("on(B,A):", on(s, "B", "A"), "| on_table(A):", on_table(s, "A"),
      "| clear(C):", clear(s, "C"), "| clear(A):", clear(s, "A"))
