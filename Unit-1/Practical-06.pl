% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 1 Introduction to AI and Intelligent Agents
% Practical  : 6
% Title      : Implement Breadth-First Search (BFS) to find the shortest path in a graph
% Question   : Experiment 6: Implement a graph traversal algorithm using Breadth-First Search (BFS) in Prolog to find the shortest path between two nodes.

:- initialization(main, main).

edge(a, b). edge(a, c). edge(b, d). edge(c, e). edge(d, g). edge(e, f). edge(f, g).
connected(X, Y) :- edge(X, Y) ; edge(Y, X).
% The queue holds reversed paths
bfs([[Goal|Path]|_], Goal, _, Result) :- !, reverse([Goal|Path], Result).
bfs([[Node|Path]|Queue], Goal, Visited, Result) :-
    findall(Next, (connected(Node, Next), \+ memberchk(Next, Visited)), Nexts0),
    sort(Nexts0, Nexts),
    findall([Next,Node|Path], member(Next, Nexts), NewPaths),
    append(Queue, NewPaths, NewQueue),
    append(Visited, Nexts, NewVisited),
    bfs(NewQueue, Goal, NewVisited, Result).
main :-
    bfs([[a]], g, [a], P), length(P, N), E is N - 1,
    format("Shortest path from a to g: ~w (~w edges)~n", [P, E]).
