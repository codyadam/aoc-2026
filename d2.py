from collections import Counter


IN = open("in.txt", "r").read()

path = "roygbv"
n = len(path)

current = 0

intructions = [x for x in IN]
jumps = []

for instruct in intructions:
    target = instruct
    jump_local = 1
    current = (current + 1) % n

    while target != path[current]:
        current = (current + 1) % n
        jump_local += 1
    jumps.append(jump_local)

print(jumps)
print(sum(jumps))


# part 2 

current = 0
colors = Counter(IN)
jumps = []
counts = sum(colors.values())

while counts > 0:
    target = path[current]
    print("looking for", target)
    while colors[target] == 0:
        if counts == 0:
            print("No more colors")
            break
        print("not found", target)
        target = path[(path.index(target) - 1) % n]
    colors[target] -= 1
    counts -= 1
    print(target)
    jump_local = 1
    current = (current + 1) % n
    while target != path[current]:
        current = (current + 1) % n
        jump_local += 1
    jumps.append(jump_local)
    
print(jumps)
print(sum(jumps))