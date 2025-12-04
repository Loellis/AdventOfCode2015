# Read input
with open('day3/input', 'r') as file:
    path = file.readlines()[0].strip()

# Initialize variables
x, y = 0, 0
visited = {(x, y)}

# Move along the path
for move in path:
    if move == '>':
        x += 1
    elif move == '<':
        x -= 1
    elif move == '^':
        y += 1
    elif move == 'v':
        y -= 1
    if (x, y) not in visited:
        visited.add((x, y))

print(len(visited))