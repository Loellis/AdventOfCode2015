# Read input
with open("day06/input") as f:
    data = [line.strip() for line in f.readlines()]

# Initialize grid
grid = [[0 for _ in range(1000)] for _ in range(1000)]

# Process each instruction
for command in data:
    # Turn on = increase by 1
    if "turn on" in command:
        coords = command.replace("turn on ", "").split(" through ")
        for x in range(int(coords[0].split(",")[0]), int(coords[1].split(",")[0]) + 1):
            for y in range(int(coords[0].split(",")[1]), int(coords[1].split(",")[1]) + 1):
                grid[x][y] += 1

    # Turn off = decrease by 1, minimum 0
    if "turn off" in command:
        coords = command.replace("turn off ", "").split(" through ")
        for x in range(int(coords[0].split(",")[0]), int(coords[1].split(",")[0]) + 1):
            for y in range(int(coords[0].split(",")[1]), int(coords[1].split(",")[1]) + 1):
                grid[x][y] = max(0, grid[x][y] - 1)

    # Toggle = increase by 2
    if "toggle" in command:
        coords = command.replace("toggle ", "").split(" through ")
        for x in range(int(coords[0].split(",")[0]), int(coords[1].split(",")[0]) + 1):
            for y in range(int(coords[0].split(",")[1]), int(coords[1].split(",")[1]) + 1):
                grid[x][y] += 2


# Count lights that are on
count_brightness = sum(sum(row) for row in grid)
print(count_brightness)
