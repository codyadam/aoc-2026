import re
from sympy import Eq, diff, integrate, solve, symbols

IN = open("in.txt", "r").read().splitlines()

var_set = {}

eqs = []

def add_symbol_if_not_exists(var):
    global var_set
    if var not in var_set:
        var_set[var] = (symbols(var + "_X"), symbols(var + "_Y"))

for line in IN:
    var, rest = line.split(" is ")
    add_symbol_if_not_exists(var)
    if match := re.fullmatch(r"at (\d+),(\d+)", rest):
        a, b = map(int, match.groups())
        x, y = var_set[var]
        eqs.append(Eq(x, a))
        eqs.append(Eq(y, b))
    elif match := re.fullmatch(r"between (\w+) and (\w+)", rest):
        var1, var2 = match.groups()
        add_symbol_if_not_exists(var1)
        add_symbol_if_not_exists(var2)
        x1, y1 = var_set[var1]
        x2, y2 = var_set[var2]
        x, y = var_set[var]
        eqs.append(Eq(x, (x1 + x2) / 2))
        eqs.append(Eq(y, (y1 + y2) / 2))
    elif match := re.fullmatch(r"([+-]?\d+),([+-]?\d+) from (\w+)", rest):
        a, b, origin = match.groups()
        a, b = int(a), int(b)
        add_symbol_if_not_exists(origin)
        other_x, other_y = var_set[origin]
        x, y = var_set[var]
        eqs.append(Eq(x, other_x + a))
        eqs.append(Eq(y, other_y + b))
    else:
        raise ValueError(f"Unrecognized line: {line!r}")

x, y = var_set["SHOVEL"]
solutions = solve(eqs)
print(solutions[x], solutions[y])

xx, yy = var_set["X"]
print(solutions[xx], solutions[yy])