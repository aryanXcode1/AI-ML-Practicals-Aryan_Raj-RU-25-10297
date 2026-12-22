# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 4 Reasoning Under Uncertainty and Game Playing
# Practical  : 24
# Title      : Implement Alpha-Beta Pruning to improve the efficiency of Min-Max search on a game tree
# Question   : Experiment 24: Write a Python program to implement Alpha-Beta Pruning and demonstrate its improved efficiency over plain Min-Max search on a given game tree.

tree = [[[3, 5], [6, 9]], [[1, 2], [0, -1]], [[7, 4], [8, 6]]]
visited = 0

def minimax(node, maxing):
    global visited
    if isinstance(node, int):
        visited += 1
        return node
    values = [minimax(c, not maxing) for c in node]
    return max(values) if maxing else min(values)

def alphabeta(node, maxing, a=float("-inf"), b=float("inf")):
    global visited
    if isinstance(node, int):
        visited += 1
        return node
    best = float("-inf") if maxing else float("inf")
    for child in node:
        v = alphabeta(child, not maxing, a, b)
        if maxing:
            best, a = max(best, v), max(a, v)
        else:
            best, b = min(best, v), min(b, v)
        if a >= b:
            break      # prune
    return best

for name, fn in [("Min-Max", minimax), ("Alpha-Beta", alphabeta)]:
    visited = 0
    print(f"{name}: value = {fn(tree, True)}, leaves evaluated = {visited}")
