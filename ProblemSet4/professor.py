import random


def main():
    level = get_level()

    problem_counter = 0
    solved_count = 0
    while problem_counter < 10:
        x = generate_integer(level)
        y = generate_integer(level)
        result = x + y

        attempts = 0
        solved = False
        while attempts < 3:
            attempts += 1
            try:
                user_sum = int(input(f"{x} + {y} = "))
                if result != user_sum:
                    raise ValueError
                else:
                    solved = True
                    solved_count += 1
                    break

            except ValueError:
                print("EEE")
                continue

        if not solved:
            print(f"{x} + {y} = {result}")

        problem_counter += 1

    print("Score:", solved_count)


def get_level():
    while True:
        try:
            level = int(input("Level: "))
            if not 0 < level < 4:
                raise ValueError
            return level
        except (ValueError, TypeError):
            pass


def generate_integer(level):
    match level:
        case 1:
            return random.randint(0, 9)
        case 2:
            return random.randint(10, 99)
        case 3:
            return random.randint(100, 999)


if __name__ == "__main__":
    main()
