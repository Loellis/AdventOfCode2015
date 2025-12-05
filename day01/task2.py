# Read input
with open('day1/input', 'r') as file:
    lines = file.readlines()


def main() -> None:
    floor = 0
    for i in range(len(lines[0])):
        if lines[0][i] == '(':
            floor += 1
        elif lines[0][i] == ')':
            floor -= 1
            if floor < 0:
                print(i + 1)
                break

if __name__ == '__main__':
    main()