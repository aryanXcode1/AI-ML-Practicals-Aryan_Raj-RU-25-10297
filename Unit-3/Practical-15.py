# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 3 Knowledge Representation and Reasoning
# Practical  : 15
# Title      : Apply the Resolution Principle and Unification to prove a theorem in First Order Logic
# Question   : Experiment 15: Write a Python program to apply the Resolution Principle and Unification to prove a theorem in First Order Logic.

# Terms: variables start with "?", predicates are tuples; "~" marks negation
from itertools import count

def is_var(t): return isinstance(t, str) and t.startswith("?")

def walk(t, s):
    while is_var(t) and t in s:
        t = s[t]
    return t

def unify(x, y, s):
    x, y = walk(x, s), walk(y, s)
    if x == y: return s
    if is_var(x): return {**s, x: y}
    if is_var(y): return {**s, y: x}
    if isinstance(x, tuple) and isinstance(y, tuple) and len(x) == len(y):
        for a, b in zip(x, y):
            s = unify(a, b, s)
            if s is None: return None
        return s
    return None

def negate(p): return p[1:] if p.startswith("~") else "~" + p
ids = count()

def rename(clause):
    n = next(ids)
    return [tuple(f"{t}_{n}" if is_var(t) else t for t in lit) for lit in clause]

def show(c): return " v ".join(f"{l[0]}({', '.join(l[1:])})" for l in c) or "EMPTY CLAUSE"

def prove(kb, goals, depth=10):
    """Linear resolution starting from the negated goal."""
    if not goals: return True
    if depth == 0: return False
    for clause in kb:
        c = rename(clause)
        for i, lit in enumerate(c):
            g = goals[0]
            if lit[0] != negate(g[0]): continue
            s = unify(g[1:], lit[1:], {})
            if s is None: continue
            new = [tuple(walk(t, s) for t in l) for l in goals[1:] + c[:i] + c[i+1:]]
            print(f"Resolve [{show(goals)}] with [{show(c)}] -> {show(new)}")
            if prove(kb, new, depth - 1): return True
    return False

# All men are mortal. Socrates is a man. Prove: Socrates is mortal.
KB = [[("~Man", "?x"), ("Mortal", "?x")], [("Man", "Socrates")]]
result = prove(KB, [("~Mortal", "Socrates")])
print("Theorem PROVED: Mortal(Socrates)" if result else "Not proved")
