# Read input
with open('day1/input', 'r') as file:
    lines = file.readlines()


def main() -> None:
    floor = 0
    for ch in lines[0]:
        if ch == '(':
            floor += 1
        elif ch == ')':
            floor -= 1

    print(floor)

if __name__ == '__main__':
    main()