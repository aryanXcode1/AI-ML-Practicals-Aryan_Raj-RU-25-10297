% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 2 Problem Solving and Searching
% Practical  : 7
% Title      : Implement Greedy Best-First Search using a heuristic function to find a path in a graph
% Question   : Experiment 7: Implement Greedy Best-First Search in Prolog, using a heuristic function to guide node expansion toward the goal.

:- initialization(main, main).

edge(s, a). edge(s, b). edge(a, c). edge(a, d). edge(b, e). edge(e, g). edge(d, g).
h(s, 10). h(a, 7). h(b, 6). h(c, 8). h(d, 4). h(e, 3). h(g, 0).
% Open list items are H-ReversedPath; lowest H is expanded first
greedy([_-[Goal|Path]|_], Goal, _, Result) :- !, reverse([Goal|Path], Result).
greedy([_-[Node|Path]|Open], Goal, Visited, Result) :-
    format("Expanding ~w~n", [Node]),
    findall(H-[N,Node|Path], (edge(Node, N), \+ memberchk(N, Visited), h(N, H)), Children),
    findall(N, member(_-[N|_], Children), Ns),
    append(Visited, Ns, V2),
    append(Open, Children, All), msort(All, Sorted),
    greedy(Sorted, Goal, V2, Result).
main :-
    h(s, H), greedy([H-[s]], g, [s], P), format("Greedy Best-First path: ~w~n", [P]).
