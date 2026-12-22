# Name       : Aryan Raj
# ERP ID     : RU-25-10297
# Unit       : Unit 4 Reasoning Under Uncertainty and Game Playing
# Practical  : 23
# Title      : Implement a 3x3 Tic-Tac-Toe game-playing agent using Min-Max game-tree heuristics
# Question   : Experiment 23: Write a Python program to implement a 3x3 Tic-Tac-Toe game-playing agent using the Min-Max algorithm (adversarial search).

from functools import lru_cache
WINS = [(0,1,2), (3,4,5), (6,7,8), (0,3,6), (1,4,7), (2,5,8), (0,4,8), (2,4,6)]

def winner(b):
    for i, j, k in WINS:
        if b[i] != " " and b[i] == b[j] == b[k]:
            return b[i]

def moves(b, p):
    return [(i, b[:i] + p + b[i+1:]) for i in range(9) if b[i] == " "]

@lru_cache(maxsize=None)
def minimax(b, p):
    w = winner(b)
    if w: return 1 if w == "X" else -1
    if " " not in b: return 0
    scores = [minimax(n, "O" if p == "X" else "X") for _, n in moves(b, p)]
    return max(scores) if p == "X" else min(scores)

def best_move(b, p):
    pick = max if p == "X" else min
    return pick(moves(b, p), key=lambda m: minimax(m[1], "O" if p == "X" else "X"))

board, player = " " * 9, "X"
while not winner(board) and " " in board:
    pos, board = best_move(board, player)
    print(f"\n{player} plays position {pos + 1}")
    print("\n".join(" | ".join(c if c != " " else "." for c in board[r:r+3]) for r in (0, 3, 6)))
    player = "O" if player == "X" else "X"
print("\nResult:", f"{winner(board)} wins" if winner(board) else "Draw (both play optimally)")
