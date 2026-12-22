% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 2 Problem Solving and Searching
% Practical  : 10
% Title      : Solve an optimization problem using Simulated Annealing to escape local optima
% Question   : Experiment 10: Implement Simulated Annealing in Prolog and compare its ability to escape local optima against plain Hill Climbing.

:- initialization(main, main).

% f has a local maximum at x=2 (value 5) and the global maximum at x=8 (value 10)
values([1,3,5,3,2,4,6,8,10,7,3]).
f(X, V) :- values(L), nth0(X, L, V).
random_neighbour(X, N) :- random_member(D, [-1, 1]), N0 is X + D, N is max(0, min(10, N0)).
hill(X, B) :-
    f(X, V),
    findall(Vn-N, (member(D, [-1,1]), N is X + D, f(N, Vn), Vn > V), L),
    ( L = [] -> B = X ; max_member(_-N2, L), hill(N2, B) ).
anneal(_, T, Best, Best) :- T < 0.01, !.
anneal(X, T, Best, Result) :-
    random_neighbour(X, N), f(X, V), f(N, Vn), Delta is Vn - V,
    ( (Delta > 0 ; random_float < exp(Delta / T)) -> Next = N ; Next = X ),
    f(Next, VNext), f(Best, VB),
    ( VNext > VB -> Best2 = Next ; Best2 = Best ),
    T2 is T * 0.99,
    anneal(Next, T2, Best2, Result).
main :-
    set_random(seed(42)),
    hill(0, H), f(H, VH), format("Hill Climbing from x=0: x=~w f=~w (stuck at local maximum)~n", [H, VH]),
    anneal(0, 20.0, 0, S), f(S, VS), format("Simulated Annealing from x=0: best x=~w f=~w~n", [S, VS]).
