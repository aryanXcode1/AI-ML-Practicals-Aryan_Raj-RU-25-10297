% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 2 Problem Solving and Searching
% Practical  : 11
% Title      : Represent a Map-Coloring problem as a CSP and solve it using backtracking search
% Question   : Experiment 11: Represent the Map-Coloring problem in Prolog as a CSP and solve it using backtracking search.

:- initialization(main, main).

% Map of Australia: variables = regions, domain = colours, neighbours must differ
colour(red). colour(green). colour(blue).
neighbours([wa-nt, wa-sa, nt-sa, nt-q, sa-q, sa-nsw, sa-v, q-nsw, nsw-v]).
assign([], A, A).
assign([R|Rs], Partial, A) :-
    colour(C), consistent(R, C, Partial), assign(Rs, [R-C|Partial], A).
consistent(R, C, Partial) :-
    neighbours(N),
    \+ ( (member(R-X, N) ; member(X-R, N)), memberchk(X-C, Partial) ).
main :-
    assign([wa, nt, sa, q, nsw, v, t], [], A0), !, reverse(A0, A),
    forall(member(R-C, A), format("~w = ~w~n", [R, C])).
