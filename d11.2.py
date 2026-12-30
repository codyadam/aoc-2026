IN = open("in.txt", "r").read().splitlines()
import re

ranges = [(2026, 2026)]
current = 2026

def get_ranges(input_range: tuple, a, op: str, b, comparator: str, comparator_value: int):
    mini, maxi = input_range
    if comparator:
        if (comparator_value >= maxi and comparator == ">") or (comparator_value <= mini and comparator == "<"):
            return [input_range]
        elif (comparator_value <= mini and comparator == ">") or (comparator_value >= maxi and comparator == "<"):
            return get_ranges(input_range, a, op, b, None, None)
        elif comparator == "<":
            return [*get_ranges((mini, comparator_value - 1), a, op, b), (comparator_value, maxi)]
        elif comparator == ">":
            return [*get_ranges((comparator_value + 1, maxi), a, op, b), (mini, comparator_value)]
    
    else:
        acc_mult = 1
        if a == "acc":
            to_add = int(b)
            if op == "-": 
                to_add = -to_add

        elif b == "acc":
            to_add = int(a)
            if op == "-": 
                to_add = -to_add
                acc_mult = -1
        
        return [(mini * acc_mult + to_add , maxi * acc_mult + to_add)]

for line in IN:
    valid = True
    new_ranges = []
    print(line)
    if match := re.match(r"acc = ([-+]?\w+) ([+-]) ([-+]?\w+)( if acc ([><]) ([+-]?\d+))?", line):
        a, op, b, _, comparator, comparator_value = match.groups()
        if comparator:
            comparator_value = int(comparator_value)
        for range in ranges:
            new_ranges.extend(get_ranges(range, a, op, b, comparator, comparator_value))
    else:
        print("INVALID LINE", line)
        exit(1)
    ranges = new_ranges



    print(ranges)
        