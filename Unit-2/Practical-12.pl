% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 2 Problem Solving and Searching
% Practical  : 12
% Title      : Solve the N-Queens problem using backtracking to satisfy CSP constraints
% Question   : Experiment 12: Implement the N-Queens problem in Prolog using backtracking, ensuring no two queens attack each other.

:- initialization(main, main).

queens(N, Qs) :- numlist(1, N, Cols), permutation(Cols, Qs), safe(Qs).
safe([]).
safe([Q|Qs]) :- no_attack(Q, Qs, 1), safe(Qs).
no_attack(_, [], _).
no_attack(Q, [Q1|Qs], D) :- abs(Q - Q1) =\= D, D1 is D + 1, no_attack(Q, Qs, D1).
print_board(Qs) :-
    length(Qs, N),
    forall(member(Q, Qs),
           ( forall(between(1, N, C), (C =:= Q -> write('Q ') ; write('. '))), nl )).
main :-
    queens(8, Qs), !, format("8-Queens solution (column in each row): ~w~n", [Qs]),
    print_board(Qs),
    findall(S, queens(8, S), All), length(All, Count), format("Total solutions: ~w~n", [Count]).
