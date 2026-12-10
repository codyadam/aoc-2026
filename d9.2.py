

from typing import Any


IN = open('in.txt', 'r').read().splitlines()

# N, E, S, W
OPEN = (True, True, True, True)
CLOSED = (False, False, False, False)
MAP = {
    'L': (True, True, False, False),
    'F': (False, True, True, False),
    'J': (True, False, False, True),
    '7': (False, False, True, True),
    '|': (True, False, True, False),
    '-': (False, True, False, True),
    # '#': CLOSED,
}
SCORES = {
    '|': 2,
    '-': 3,
    'F': 5,
    '7': 7,
    'L': 11,
    'J': 13,
    '.': 0,
    # '#': 0,
}
NEIGH = [
    (0,-1),
    (1,0),
    (0,1),
    (-1,0),
]
REVERSE_MAP = {v: k for k,v in MAP.items()}
W = len(IN[0])
H = len(IN)

grid: dict[tuple[int,int], tuple[bool, bool, bool, bool]] = {}
todo = set()
for y,line in enumerate(IN):
    for x,c in enumerate(line):
        if c == '.':
            grid[(x,y)] = None
            todo.add((x,y))
        if c == '#':
            grid[(x,y)] = CLOSED
        if c in MAP:
            grid[(x,y)] = MAP[c]


def print_grid():
    for y in range(H):
        for x in range(W):
            print(REVERSE_MAP.get(grid.get((x,y), OPEN), '.'), end=' ')
        print()

def get_options(x, y):
    out = []
    for i,d in enumerate(NEIGH):
        dx,dy = d
        if (x+dx, y+dy) not in grid:
            out.append(False)
            continue
        cell = grid[(x+dx, y+dy)]
        if cell is None:
            out.append("*")
        else:
            data = cell[(i+2)%4]
            if data is None:
                out.append("*")
            else:
                out.append(data)
    options = [[]]
    for step in out:
        new_options = []
        if step == "*":
            for option in options:
                new_options.append(option + [True])
                new_options.append(option + [False])
        else:
            for option in options:
                new_options.append(option + [step])
        options = new_options
    return [tuple(x) for x in options]

def count_grid():
    count = 0
    for y in range(H):
        for x in range(W):
            cell = REVERSE_MAP.get(grid.get((x,y), OPEN), ".")
            value = SCORES[cell] * ((1000 * x) + y + 1)
            print(value, cell, (x,y))
            count += value 
    return count

print_grid()

stop = False
to_add = []
while not stop:
    stop = True
    for (x,y) in todo.copy():
        options = get_options(x, y)
        only_option = [x for x in options if x in REVERSE_MAP and x != OPEN]
        if len(only_option) == 1:
            to_add.append((x,y, only_option[0]))
            todo.remove((x,y))
            stop = False
            print("added", REVERSE_MAP[only_option[0]], "at", x, y)
    for (x,y,option) in to_add:
        grid[(x,y)] = option
    to_add = []

print_grid()

print(count_grid())