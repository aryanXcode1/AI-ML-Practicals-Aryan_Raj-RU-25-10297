% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 1 Introduction to AI and Intelligent Agents
% Practical  : 5
% Title      : Classify students as topper, average, and fail using rule-based reasoning
% Question   : Experiment 5: Create a Prolog program for Student Performance Analysis that identifies toppers, average performers, and failed students using rules.

:- initialization(main, main).

% student(Name, Marks)
student(aryan, 91). student(priya, 78). student(rahul, 34). student(neha, 55). student(amit, 85).
category(M, topper)  :- M >= 85.
category(M, average) :- M >= 40, M < 85.
category(M, fail)    :- M < 40.
main :-
    forall((student(N, M), category(M, C)), format("~w : ~w marks -> ~w~n", [N, M, C])),
    findall(N, (student(N, M), category(M, topper)), T), format("Toppers: ~w~n", [T]),
    findall(N, (student(N, M), category(M, fail)), F), format("Failed: ~w~n", [F]).
