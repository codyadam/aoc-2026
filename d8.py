IN = open("in.txt").read().splitlines()

SEED = IN[0].split(": ")[1]
START = int(IN[1].split(": ")[1])
LEN = int(IN[2].split(": ")[1])

# simulation

def step(last, i):
    output = last + last[i:i+i+1][::-1]
    return output

current = SEED
i = 0
while len(current) < START + LEN:
    current = step(current, i)
    i += 1
    print(i, current)

print(current[START-1:START+LEN-1])