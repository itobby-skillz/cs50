def main():
    while True:
        try:
            fraction = input("Fraction: ").strip()
            percent = convert(fraction)
        except (ValueError, ZeroDivisionError):
            pass
        else:
            print(gauge(percent))
            break


def convert(fraction):
    split_ch = "/"
    if (split_ch not in fraction) | (fraction.count(split_ch) > 1):
        raise ValueError("Invalid Fraction")
    x, y = fraction.split(split_ch)
    part = int(x)
    whole = int(y)
    if whole == 0:
        raise ZeroDivisionError
    if part > whole:
        raise ValueError

    return round(part/whole * 100)


def gauge(percentage):
    if percentage <= 1:
        return "E"
    elif percentage >= 99:
        return "F"
    else:
        return f"{percentage}%"


if __name__ == "__main__":
    main()
