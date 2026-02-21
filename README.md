# Brainfunc

Brainfunc is a simple BrainF*** transpiler, consisting of a single `main.py` file. It adds support for functions (although they are more similar to macros), constant variables, number expansion, and comments. It removes a lot of the annoying parts of the esolang, such as inserting the number 412 by hand, but keeps the abstraction by not having actual variables or enhanced expressions.

The program can be run by running `main.py` in the same directoy as a `brainfunc.txt` file, and it will output a transpiled `transpiled.bf` file, that can be run by BrainF***.

`brainfunc.txt` currently has example code, with two constants and a multiplication function, that multiplies `15 * 6 = 85`, which is outputted as `A` in ASCII.
