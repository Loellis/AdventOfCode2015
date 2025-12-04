# Read input
with open('day2/input', 'r') as file:
    lines = file.readlines()

def calc_square_feet(boxes) -> int:
    for box in boxes:
        l, w, h = map(int, box.split('x'))
        side1 = l * w
        side2 = w * h
        side3 = h * l
        surface_area = 2 * (side1 + side2 + side3)
        slack = min(side1, side2, side3)
        yield surface_area + slack

total = sum(calc_square_feet(lines))

print(total)