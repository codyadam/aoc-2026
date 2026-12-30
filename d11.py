IN = open("in.txt", "r").read().splitlines()
import re

current = 2026
for line in IN:
    valid = True
    print(line)
    if match := re.match(r"acc = ([-+]?\w+) ([+-]) ([-+]?\w+)( if acc ([><]) ([+-]?\d+))?", line):

        a, op, b, _, comparator, comparator_value = match.groups()

        valid = comparator == None
        if comparator == "<":
            if current < int(comparator_value):
                valid = True
        elif comparator == ">":
            if current > int(comparator_value):
                valid = True
        if valid:
            a_val = current if a == "acc" else int(a)
            b_val = current if b == "acc" else int(b)
            if op == "+":
                current = a_val + b_val
            else:
                current = a_val - b_val
        else:
            print("SKIPPED")

    print("->", current)
        