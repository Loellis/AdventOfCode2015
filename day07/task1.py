# Read input
with open("day07/input") as f:
    data = [line.strip() for line in f if line.strip()]


# Parse instructions into a mapping: target -> expression tokens
wires = {}
for line in data:
    expr, target = line.split(' -> ')
    tokens = expr.split()
    wires[target] = tokens

# Cache for memoization
cache = {}

def get_value(token):
    """Return the integer value for a token which may be a number or a wire name."""
    if token.isdigit():
        return int(token)
    return evaluate(token)

def evaluate(wire):
    """Recursively evaluate the signal for `wire` using memoization."""
    if wire in cache:
        return cache[wire]

    if wire not in wires:
        # If wire is not in instructions but is numeric string, handle it.
        if wire.isdigit():
            val = int(wire)
            cache[wire] = val
            return val
        raise ValueError(f"Unknown wire or token: {wire}")

    tokens = wires[wire]

    if len(tokens) == 1:
        # Direct assignment: '123' or another wire
        val = get_value(tokens[0])
    elif len(tokens) == 2:
        # NOT operation: ['NOT', x]
        op, src = tokens
        if op != 'NOT':
            raise ValueError(f"Unknown unary op: {op}")
        val = ~get_value(src) & 0xFFFF
    elif len(tokens) == 3:
        left, op, right = tokens
        lval = get_value(left)
        # For LSHIFT/RSHIFT right is a number; for AND/OR it may be a wire or number
        if op in ('LSHIFT', 'RSHIFT'):
            shift = int(right)
            if op == 'LSHIFT':
                val = (lval << shift) & 0xFFFF
            else:
                val = lval >> shift
        else:
            rval = get_value(right)
            if op == 'AND':
                val = lval & rval
            elif op == 'OR':
                val = lval | rval
            else:
                raise ValueError(f"Unknown binary op: {op}")
    else:
        raise ValueError(f"Unrecognized token length for wire {wire}: {tokens}")

    val &= 0xFFFF
    cache[wire] = val
    return val


if __name__ == '__main__':
    # Compute and print the signal for wire 'a'
    result = evaluate('a')
    print(result)

