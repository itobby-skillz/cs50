def is_only_alphanumeric(s):
    numbers = sum(c.isnumeric() for c in s)
    alphabets = sum(c.isalpha() for c in s)
    return len(s) - numbers - alphabets == 0


def starts_with_two_letters(s):
    for c in s[:2]:  # same as s[0:2]
        if not c.isalpha():
            return False
    return True


def is_min_max_letters_numbers(s):
    min_count, max_count = 2, 6
    return min_count <= len(s) <= max_count


def ends_with_numbers_if_any(s):
    numbers = sum(c.isnumeric() for c in s)

    if numbers == 0:
        return True

    if s[-numbers] == "0":
        return False

    for c in s[-numbers:]:
        if not c.isnumeric():
            return False
    return True


def main():
    plate = input("Plate: ")
    print("Valid" if is_valid(plate) else "Invalid")


def is_valid(s):
    min_max = is_min_max_letters_numbers(s)
    starts_with_letters = starts_with_two_letters(s)
    ends_with_numbers = ends_with_numbers_if_any(s)
    is_alphanumeric = is_only_alphanumeric(s)
    return (
        min_max &
        starts_with_letters
        & ends_with_numbers
        & is_alphanumeric
    )


if __name__ == "__main__":
    main()
