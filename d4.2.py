from itertools import combinations_with_replacement
from itertools import product
from math import ceil
IN = open('in.txt', 'r').read().splitlines()

ALPHABET = "roygbv"


def can_fold(line, length):
    sub_lines = []
    n = ceil(len(line) / length)
    for i in range(n):
        sub_lines.append(line[i*length:(i+1)*length])

    # can stack?
    for i in range(length):
        chars = set()
        for row in range(n):
            sub_line = sub_lines[row]
            if len(sub_line) <= i:
                continue
            chars.add(sub_line[i])
        if "?" in chars:
            chars.remove("?")
        if len(chars) > 1:
            return False
    return True

# part 1 

s = 0
for line in IN:
    for i in range(1, len(line)+1):
        if can_fold(line, i):
            s += i
            break

print(s)

# part 2

line = "".join(IN) 
print(line)
for i in range(1, len(line)+1):
    if can_fold(line, i):
        s += i
        print(i)
        break


