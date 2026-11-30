from main import solve_case


def ask_count(prompt):
    while True:
        try:
            count = int(input(prompt))
        except ValueError:
            count = 0

        if 1 <= count <= 100:
            return count
        print("Enter a whole number from 1 to 100.")


def ask_values(expected_count):
    while True:
        line = input(f"Enter {expected_count} space-separated integers: ")
        try:
            values = list(map(int, line.split()))
        except ValueError:
            print("Use whole numbers separated by spaces, such as -2 5 0.")
            continue

        if all(-100 <= value <= 100 for value in values):
            return line, len(values)
        print("Each integer must be between -100 and 100.")


def main():
    print("HENNGE fourth-power calculator")
    print("The sum includes zero and negative numbers.")
    case_count = ask_count("How many test cases? ")

    for case_number in range(1, case_count + 1):
        print(f"\nCase {case_number} of {case_count}")
        expected_count = ask_count("How many integers should this case contain? ")
        line, actual_count = ask_values(expected_count)
        result = solve_case(expected_count, line)
        print(f"Result: {result}")
        if result == -1:
            print(f"Expected {expected_count} values, received {actual_count}.")


if __name__ == "__main__":
    try:
        main()
    except (EOFError, KeyboardInterrupt):
        print("\nInput ended.")
