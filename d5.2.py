from itertools import product
from typing import List, Tuple
IN = open('in.txt', 'r').read()


buttons = [s[1:-1] for s in IN.split(" ")]

cache = {}
def do(button: str, current= "0"):
    output = current
    if button == "bksp":
        output = current[:-1]
        if output == "":
            output = "0"
    elif button == "oct":
        output = format(int(current), "o")
    elif "->" in button:
        a, b = button.split("->")
        output = current.replace(a, b)
    elif "/" in button:
        a = int(button[1:])
        output = str(int(current) // a)
    elif "*" in button:
        a = int(button[1:])
        output = str(int(current) * a)
    else:
        if current == "0":
            output = button
        else:
            output = current + button
    if len(output) > 4:
        return current
    return output
    

q = [("0", button) for button in buttons]
while len(q):
    sequence = q.pop(0)
    if sequence in cache:
        continue
    else:
        current, button = sequence
        output = do(button, current)
        cache[(current, button)] = output
        for button in buttons:
            q.append((output, button))

print(sum(set([int(x) for x in cache.values()])))
