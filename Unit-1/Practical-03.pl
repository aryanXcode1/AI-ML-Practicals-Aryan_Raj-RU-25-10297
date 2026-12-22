% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 1 Introduction to AI and Intelligent Agents
% Practical  : 3
% Title      : Perform append, reverse, member search, and list length operations
% Question   : Experiment 3: Write a Prolog program to perform list manipulation operations (appending two lists, reversing a list, and searching for an element).

:- initialization(main, main).

my_append([], L, L).
my_append([H|T], L, [H|R]) :- my_append(T, L, R).
my_reverse([], []).
my_reverse([H|T], R) :- my_reverse(T, RT), my_append(RT, [H], R).
my_member(X, [X|_]).
my_member(X, [_|T]) :- my_member(X, T).
my_length([], 0).
my_length([_|T], N) :- my_length(T, M), N is M + 1.
main :-
    my_append([1,2,3], [4,5], L), format("Append: ~w~n", [L]),
    my_reverse(L, R), format("Reverse: ~w~n", [R]),
    ( my_member(3, L) -> writeln('3 is a member') ; writeln('3 is not a member') ),
    ( my_member(9, L) -> writeln('9 is a member') ; writeln('9 is not a member') ),
    my_length(L, N), format("Length: ~w~n", [N]).
