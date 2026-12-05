from itertools import product
from typing import List, Tuple
IN = open('in.txt', 'r').read()


buttons = [s[1:-1] for s in IN.split(" ")]

options = []
for i in range(1,4):
    new_options = list(product(buttons,repeat=i))
    print(new_options)
    options.extend(new_options)

cache = {}

def dp(button_sequence: Tuple[str]):
    global cache
    if button_sequence in cache:
        return cache[button_sequence]
    current = "0"
    if len(button_sequence) == 0:
        return current
    if len(button_sequence) != 1:
        current = dp(button_sequence[:-1])

    last_op = button_sequence[-1]
    output = current
    if last_op == "bksp":
        output = current[:-1]
        if output == "":
            output = "0"
    elif last_op == "oct":
        output = format(int(current), "o")
    elif "->" in last_op:
        a, b = last_op.split("->")
        output = current.replace(a, b)
    elif "/" in last_op:
        a = int(last_op[1:])
        output = str(int(current) // a)
    elif "*" in last_op:
        a = int(last_op[1:])
        output = str(int(current) * a)
    else:
        if current == "0":
            output = last_op
        else:
            output = current + last_op
    cache[button_sequence] = output
    return output
    
for option in options:
    print(option)
    print(dp(option))
print(sum(set([int(x) for x in cache.values()])))
