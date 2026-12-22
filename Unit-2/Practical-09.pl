% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 2 Problem Solving and Searching
% Practical  : 9
% Title      : Implement Hill Climbing for optimization problems
% Question   : Experiment 9: Implement the Hill Climbing Algorithm to find the optimum solution for a numerical optimization problem.

:- initialization(main, main).

% Maximise f(x) = -(x-7)^2 + 49
f(X, Y) :- Y is -(X - 7) * (X - 7) + 49.
neighbour(X, N) :- N is X + 1.
neighbour(X, N) :- N is X - 1.
climb(X, Best) :-
    f(X, V), format("x = ~w, f(x) = ~w~n", [X, V]),
    findall(Vn-N, (neighbour(X, N), f(N, Vn)), L), max_member(VBest-NBest, L),
    ( VBest > V -> climb(NBest, Best) ; Best = X ).
main :-
    climb(0, B), f(B, V), format("Optimum solution: x = ~w, f(x) = ~w~n", [B, V]).
