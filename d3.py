IN = open("in.txt", "r").read()

grid = set()
for y, line in enumerate(IN.split("\n")):
    for x, tree in enumerate(line):
        if tree == "#":
            grid.add((x, y))
    

print(grid)

square_count = 0
for (x, y) in grid:
    for (x2, y2) in grid:
        if x2 > x or y2 > y:
            continue
        if x-x2 != y-y2: 
            continue # not a square
        if (x2, y2) in grid:
            if (x2, y) in grid and (x, y2) in grid and x2 != x and y2 != y:
                square_count += 1
                print(x2, y2, "with", x, y, "and", x, y2, "and", x2, y)

print(square_count)

# part 2

square_set = set()
for pos in grid:
    for pos2 in grid:
        if pos2 == pos:
            continue
        d = (pos2[0] - pos[0], pos2[1] - pos[1])
        d_rot90 = (-d[1], d[0])

        pos_with_d = (pos[0] + d_rot90[0], pos[1] + d_rot90[1])
        post2_with_d = (pos2[0] + d_rot90[0], pos2[1] + d_rot90[1])

        if pos_with_d in grid and post2_with_d in grid:
            square =tuple(sorted([pos, pos2, pos_with_d, post2_with_d]))
            square_set.add(square)
            print(square)


print(len(square_set))

