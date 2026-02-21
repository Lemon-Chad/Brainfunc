
#Brain Func Language

program = open("brainfunc.txt", "r").read()
functions = {}
values = {}

symbols = list("+-<>[],.{}&!")
skip = [" ", "\n", "\t"]
idx = 0

def makeIdentifier(exit=None):
    global idx
    char = program[idx]
    identifier = ""
    while char not in symbols and char not in skip and char != exit and idx < len(program):
        identifier += char
        idx += 1
        if idx < len(program):
            char = program[idx]
    return identifier

def skipAhead():
    global idx
    while idx < len(program) and program[idx] in skip:
        idx += 1

def parse(exit=None):
    global idx
    out = ""
    char = program[idx]
    while idx < len(program) and exit != char:
        if (char not in symbols or char in '&!#') and char not in skip:
            if char == '&':
                idx += 1
                identifier = makeIdentifier('{')
                if program[idx] != '{': skipAhead()
                idx += 1
                func = parse('}')
                idx += 1
                functions[identifier] = func

            elif char == '$':
                idx += 1
                identifier = makeIdentifier()
                if identifier in values:
                    out += ("+" if values[identifier][1] else "-") * values[identifier][0]

            elif char == '!':
                idx += 1
                identifier = makeIdentifier('=')
                if program[idx] != '=': skipAhead()
                idx += 1
                num = ""
                skipAhead()
                char = program[idx]
                negative = char == '-'
                if negative:
                    idx += 1
                    char = program[idx]
                while char in '0123456789':
                        
                    num += char
                    idx += 1
                    char = program[idx]
                values[identifier] = (int(num) if num != "" else 0), negative
            
            elif char == '#':
                while idx < len(program) and program[idx] != '\n':
                    idx += 1

            else:
                identifier = makeIdentifier()
                if identifier in functions:
                    out += functions[identifier]
                elif identifier in values:
                    out += ("-" if values[identifier][1] else "+") * values[identifier][0]
        else:
            if char not in skip:
                out += char
            idx += 1
        if idx < len(program):
            char = program[idx]
    return out

open("transpiled.bf", "w+").write(parse())

