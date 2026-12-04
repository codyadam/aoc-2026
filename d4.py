from itertools import combinations_with_replacement
from itertools import product
IN = open('in.txt', 'r').read().splitlines()

ALPHABET = "roygbv"

def check_window(window, line):
    for i in range(len(line)):
        if line[i] == window[i % len(window)]:
            continue
        elif line[i] == "?":
            continue
        else:
            return False
    return True

def run_line(line):
    N = len(line)
    for win_length in range(1, N+1):
        for window in product(ALPHABET, repeat=win_length):
            if check_window(window, line):
                return win_length
    return -1


windows_lengths = []
for line in IN:
    windows_lengths.append(run_line(line))

print(sum(windows_lengths))


