# Read input
with open('day5/input', 'r') as file:
    strings = [line.strip() for line in file.readlines()]

def is_nice(s: str) -> bool:
    # Check for disallowed substrings
    disallowed = ['ab', 'cd', 'pq', 'xy']
    for sub in disallowed:
        if sub in s:
            return False

    # Count vowels
    vowels = sum(1 for ch in s if ch in 'aeiou')
    if vowels < 3:
        return False

    # Check for double letters
    for i in range(len(s) - 1):
        if s[i] == s[i + 1]:
            return True
    
    return False

def count_nice_strings(strings) -> int:
    return sum(1 for s in strings if is_nice(s))

if __name__ == '__main__':
    print(count_nice_strings(strings))
    
