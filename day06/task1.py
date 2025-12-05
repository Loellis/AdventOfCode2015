# Read input
with open("day06/input") as f:
    data = [line.strip() for line in f.readlines()]

# Initialize grid
grid = [[0 for _ in range(1000)] for _ in range(1000)]

# Process each instruction
for command in data:
    # Turn on = set to 1
    if "turn on" in command:
        coords = command.replace("turn on ", "").split(" through ")
        for x in range(int(coords[0].split(",")[0]), int(coords[1].split(",")[0]) + 1):
            for y in range(int(coords[0].split(",")[1]), int(coords[1].split(",")[1]) + 1):
                grid[x][y] = 1

    # Turn off = set to 0
    if "turn off" in command:
        coords = command.replace("turn off ", "").split(" through ")
        for x in range(int(coords[0].split(",")[0]), int(coords[1].split(",")[0]) + 1):
            for y in range(int(coords[0].split(",")[1]), int(coords[1].split(",")[1]) + 1):
                grid[x][y] = 0

    # Toggle = flip between 0 and 1
    if "toggle" in command:
        coords = command.replace("toggle ", "").split(" through ")
        for x in range(int(coords[0].split(",")[0]), int(coords[1].split(",")[0]) + 1):
            for y in range(int(coords[0].split(",")[1]), int(coords[1].split(",")[1]) + 1):
                grid[x][y] = 1 - grid[x][y]


# Count lights that are on
count_on = sum(sum(row) for row in grid)
print(count_on)

