% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 1 Introduction to AI and Intelligent Agents
% Practical  : 2
% Title      : Implement arithmetic operations, Factorial, and Fibonacci Series using recursion
% Question   : Experiment 2: Implement a Prolog program to demonstrate basic arithmetic operations, finding the Factorial of a number, and generating the Fibonacci series.

:- initialization(main, main).

factorial(0, 1).
factorial(N, F) :- N > 0, M is N - 1, factorial(M, G), F is N * G.
fib(0, 0).
fib(1, 1).
fib(N, F) :- N > 1, A is N - 1, B is N - 2, fib(A, X), fib(B, Y), F is X + Y.
main :-
    A = 20, B = 6,
    S is A + B, D is A - B, P is A * B, Q is A / B, R is A mod B,
    format("A=~w B=~w Sum=~w Diff=~w Product=~w Quotient=~4f Mod=~w~n", [A,B,S,D,P,Q,R]),
    factorial(5, F), format("Factorial of 5 = ~w~n", [F]),
    findall(X, (between(0, 9, I), fib(I, X)), L), format("First 10 Fibonacci numbers: ~w~n", [L]).
