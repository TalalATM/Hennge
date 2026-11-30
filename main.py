def solve_case(expected_count, values_line):
    tokens = values_line.split()
    if len(tokens) != expected_count:
        return -1

    values = map(int, tokens)
    nonpositive_values = filter(lambda value: value <= 0, values)
    return sum(map(lambda value: value ** 4, nonpositive_values))


def read_cases(remaining, results):
    if remaining == 0:
        return

    expected_count = int(input())
    results.append(solve_case(expected_count, input()))
    read_cases(remaining - 1, results)


def main():
    case_count = int(input())
    results = []
    read_cases(case_count, results)
    print(*results, sep="\n", flush=True)


if __name__ == "__main__":
    main()
