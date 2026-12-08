IN = open("in.txt").read().splitlines()

SEED = IN[0].split(": ")[1]
START = int(IN[1].split(": ")[1])  + 100000000000000
LEN = int(IN[2].split(": ")[1])
N = len(SEED)

MAP = {}
i = 0
add = 1
current = N
MAP[i] = current
while current < START + LEN:
    current = current  + add 
    i += 1
    MAP[i] = current
    add += 1


def get_step(pos):
    for step, length in MAP.items():
        if length > pos:
            return step
    return -1

def find_prev_pos(pos):
    step = get_step(pos)
    if step == 0:
        print(SEED[pos], end="")
        return -1
    step_start = MAP[step - 1]
    offset = pos - step_start
    original_pos = step - 1 + step - 1 - offset 
    return original_pos


for pos in range(START - 1, START + LEN - 1):
    index = pos
    while index != -1:
        index = find_prev_pos(index)
        pass
print()