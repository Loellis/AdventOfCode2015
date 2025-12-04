with open('day2/input', 'r') as file:
    lines = file.readlines()

def ribbon_for_box(dims: str) -> int:
    l, w, h = map(int, dims.split('x'))
    sides = sorted([l, w, h])
    smallest_perimeter = 2 * (sides[0] + sides[1])
    bow = l * w * h
    return smallest_perimeter + bow

def total_ribbon(lines) -> int:
    return sum(ribbon_for_box(line.strip()) for line in lines if line.strip())

print(total_ribbon(lines))
