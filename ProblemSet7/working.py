import re
import sys


def main():
    try:
        print(convert(input("Hours: ").strip()))
    except ValueError as e:
        sys.exit(e.args[0])


def get_24_hour_time(hour, minute, meridian):
    hour = int(hour)
    minute = 0 if minute is None else int(minute)

    if (not 0 <= hour <= 12) or (not 0 <= minute <= 59):
        raise ValueError()

    if meridian == "pm" and hour != 12:
        hour += 12
    elif meridian == "am" and hour == 12:
        hour = 0
    return f"{hour:02d}:{minute:02d}"


def convert(s):  # 9:00 AM to 5:00 PM
    if matches := re.search(r"^(\d{1,2}):?(\d{1,2})? ([APM]{2}) to (\d{1,2}):?(\d{1,2})? ([APM]{2})$",
                            s, re.IGNORECASE):
        start_hr, start_min, start_meridian, end_hr, end_min, end_meridian = matches.groups()
        start_time = get_24_hour_time(start_hr, start_min, start_meridian.lower())
        end_time = get_24_hour_time(end_hr, end_min, end_meridian.lower())

        return f"{start_time} to {end_time}"
    else:
        raise ValueError()


if __name__ == "__main__":
    main()
