# Read input
with open('day3/input', 'r') as file:
    path = file.readlines()[0].strip()

# Initialize variables
x, y, robo_x, robo_y = 0, 0, 0, 0
visited = {(x, y)}

def move_and_mark(moves: str, pos: list, visited: set) -> None:
    for move in moves:
        if move == '>':
            pos[0] += 1
        elif move == '<':
            pos[0] -= 1
        elif move == '^':
            pos[1] += 1
        elif move == 'v':
            pos[1] -= 1
        
        if (pos[0], pos[1]) not in visited:
            visited.add((pos[0], pos[1]))

# Move santa
move_and_mark(path[::2], [x, y], visited)
# Move robo-santa
move_and_mark(path[1::2], [robo_x, robo_y], visited)

print(len(visited))