import sys
import inflect
from minute_calculator import MinuteCalculator


def main():
    try:
        dob = input("Date of Birth: ").strip()
        minute_diff = MinuteCalculator(dob).get_dates_difference()
        p = inflect.engine()
        print(p.number_to_words(minute_diff).capitalize(), "minutes")
    except ValueError as e:
        sys.exit(e.args[0])


if __name__ == "__main__":
    main()
