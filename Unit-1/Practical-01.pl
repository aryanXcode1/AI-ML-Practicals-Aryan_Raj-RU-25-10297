% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 1 Introduction to AI and Intelligent Agents
% Practical  : 1
% Title      : Create a simple Knowledge Base using facts, predicates, clauses, and goals (Student-Course Database)
% Question   : Experiment 1: Write a basic Visual Prolog program to define a simple Knowledge Base of facts (e.g., student-course enrollment or a "likes" relationship database) to understand the core structure of Domains, Predicates, Clauses, and Goals.

:- initialization(main, main).

% Facts: student(Name), course(Name), enrolled(Student, Course), likes(Student, Course)
student(aryan). student(priya). student(rahul).
course(ai). course(dbms). course(maths).
enrolled(aryan, ai). enrolled(aryan, maths). enrolled(priya, ai). enrolled(rahul, dbms).
likes(aryan, ai). likes(priya, maths).
% Rules
classmates(X, Y) :- enrolled(X, C), enrolled(Y, C), X @< Y.
enjoys_course(S, C) :- enrolled(S, C), likes(S, C).
% Goals
main :-
    findall(S-C, enrolled(S, C), E), format("Enrollments: ~w~n", [E]),
    findall(S, enrolled(S, ai), A), format("Students in AI: ~w~n", [A]),
    findall(X-Y, classmates(X, Y), M), format("Classmates: ~w~n", [M]),
    findall(S-C, enjoys_course(S, C), L), format("Enrolled and likes: ~w~n", [L]).
