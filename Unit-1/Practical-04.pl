% Name       : Aryan Raj
% ERP ID     : RU-25-10297
% Unit       : Unit 1 Introduction to AI and Intelligent Agents
% Practical  : 4
% Title      : Develop a timetable database and answer queries regarding faculty, subjects, and classrooms
% Question   : Experiment 4: Develop a Visual Prolog program to represent a College Timetable Knowledge Base and answer queries about faculty, subjects, and classrooms.

:- initialization(main, main).

% class(Subject, Faculty, Room, Day, Time)
class(ai, sharma, r101, monday, '09:00').
class(dbms, verma, r102, monday, '10:00').
class(maths, gupta, r101, tuesday, '09:00').
class(python, sharma, lab1, wednesday, '11:00').
teaches(F, S) :- class(S, F, _, _, _).
main :-
    findall(S, teaches(sharma, S), A), format("Subjects taught by Sharma: ~w~n", [A]),
    class(dbms, F, R, D, T), format("DBMS: faculty=~w room=~w day=~w time=~w~n", [F,R,D,T]),
    findall(S-D2, class(S, _, r101, D2, _), B), format("Classes in room r101: ~w~n", [B]),
    findall(S-Fa, class(S, Fa, _, monday, _), C), format("Monday classes: ~w~n", [C]).
