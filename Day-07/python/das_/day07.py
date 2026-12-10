import re

import sympy as sp

instructions: list[str] = open("input.txt").read().split("\n")
variables: dict[str, tuple[sp.Symbol, sp.Symbol]] = dict()
system = list()

def get_var(name):
    if name not in variables:
        variables[name] = (sp.Symbol(f"x_{name}"), sp.Symbol(f"y_{name}"))
    return variables[name]

def add_position(name, x, y):
    vars = get_var(name)
    system.append(vars[0] - x)
    system.append(vars[1] - y)

def add_relative(name, name2, dx, dy):
    (x1, y1) = get_var(name)
    (x2, y2) = get_var(name2)

    system.append(x1 - x2 - dx)
    system.append(y1 - y2 - dy)

def add_between(name, name2, name3):
    (x1, y1) = get_var(name)
    (x2, y2) = get_var(name2)
    (x3, y3) = get_var(name3)

    system.append(2 * x1 - x2 - x3)
    system.append(2 * y1 - y2 - y3)

def solve(system):
    all_vars = [var for vars in variables.values() for var in vars]
    solution = sp.linsolve(system, all_vars)

    return all_vars, solution

def get_value(all_vars, solution, location):
    index = all_vars.index(get_var(location)[0])
    return ",".join([str(t) for t in [next(iter(solution))[index + i] for i in range(2)]])

def build_system(instructions):
    for instruction in instructions:
        if match := re.search(r'(\w+) is at (\d+),(\d+)', instruction):
            add_position(match[1], int(match[2]), int(match[3]))
        elif match := re.search(r'(\w+) is ([+-]\d+),([+-]\d+) from (\w+)', instruction):
            add_relative(match[1], match[4], int(match[2]), int(match[3]))
        elif match := re.search(r'(\w+) is between (\w+) and (\w+)', instruction):
            add_between(match[1], match[2], match[3])

build_system(instructions)
all_vars, solution = solve(system)
print("Part 1:", get_value(all_vars, solution, "SHOVEL"))
print("Part 2:", get_value(all_vars, solution, "X"))
