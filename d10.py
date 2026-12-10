IN = open("in.txt").read()
puzzles = IN.split("\n\n")

NEIGH = [(-1,0), (1,0), (0,-1), (0,1)]

def solve(puzzle):
    walls = set()
    robots = []
    shelters = []
    for y, line in enumerate(puzzle.splitlines()):
        for x, char in enumerate(line):
            if char == "#":
                walls.add((x,y))
            if char == "@":
                robots.append((x,y))
            if char == "S":
                shelters.append((x,y))

    def dfs(pos, visited, steps):
        new_visited = visited.copy()
        new_visited.add(pos)
        if pos in shelters:
            return steps
        min_steps = float('inf')
        for dx, dy in NEIGH:
            new_pos = (pos[0] + dx, pos[1] + dy)
            if new_pos in walls or new_pos in new_visited:
                continue
            min_steps = min(min_steps, dfs(new_pos, new_visited, steps + 1))
        return min_steps

    steps_total = 0
    for robot in robots:
        steps = dfs(robot, set(), 0)
        print(robot, steps)
        steps_total += steps
    return steps_total

total = 1
for puzzle in puzzles:
    total *= solve(puzzle)
print(total)