# Read input
with open('day5/input', 'r') as file:
    strings = [line.strip() for line in file.readlines()]

def is_nice(s: str) -> bool:
    # Pair of any two letters that appears at least twice without overlapping
    pair_found = False
    pairs = {}
    for i in range(len(s) - 1):
        pair = s[i:i+2]
        if pair in pairs:
            if i - pairs[pair] >= 2:
                pair_found = True
                break
        else:
            pairs[pair] = i

    # One letter repeated with exactly one letter between them
    repeat_found = False
    for i in range(len(s) - 2):
        if s[i] == s[i + 2]:
            repeat_found = True
            break

    return pair_found and repeat_found



def count_nice_strings(strings) -> int:
    return sum(1 for s in strings if is_nice(s))

if __name__ == '__main__':
    print(count_nice_strings(strings))
    
