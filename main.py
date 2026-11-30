def solve_case(expected_count, values_line):
    tokens = values_line.split()
    if len(tokens) != expected_count:
        return -1

    values = map(int, tokens)
    nonpositive_values = filter(lambda value: value <= 0, values)
    return sum(map(lambda value: value ** 4, nonpositive_values))
