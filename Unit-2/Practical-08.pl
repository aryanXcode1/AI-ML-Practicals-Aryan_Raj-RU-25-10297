% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 2 Problem Solving and Searching
% Practical  : 8
% Title      : Implement the A* Search algorithm to find the optimal path using path cost and heuristic estimate
% Question   : Experiment 8: Implement the A* Search algorithm in Prolog, combining path cost (g) and heuristic estimate (h) to find the optimal path.

:- initialization(main, main).

% edge(From, To, Cost)
edge(s, a, 1). edge(s, b, 4). edge(a, b, 2). edge(a, c, 5). edge(a, d, 12).
edge(b, c, 2). edge(c, d, 3).
h(s, 7). h(a, 6). h(b, 4). h(c, 2). h(d, 0).
% Open list items are n(F, G, ReversedPath), kept in order of F = G + H
astar([n(_, G, [Goal|Path])|_], Goal, P, G) :- !, reverse([Goal|Path], P).
astar([n(F, G, [Node|Path])|Open], Goal, P, Cost) :-
    format("Expanding ~w (g=~w, f=~w)~n", [Node, G, F]),
    findall(n(F2, G2, [N,Node|Path]),
            (edge(Node, N, C), \+ memberchk(N, [Node|Path]), h(N, H), G2 is G + C, F2 is G2 + H),
            Children),
    append(Open, Children, All), msort(All, Sorted),
    astar(Sorted, Goal, P, Cost).
main :-
    h(s, H), astar([n(H, 0, [s])], d, P, C),
    format("Optimal path: ~w with cost ~w~n", [P, C]).
