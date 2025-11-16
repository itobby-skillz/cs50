def main():
    percent = get_percentage()
    if percent >= 0.99:
        print("F")
    elif percent <= 0.1:
        print("E")
    else:
        print(f"{round(percent * 100)}%")


def get_percentage():
    while True:
        fraction = input("Fraction: ").strip()
        split_ch = "/"
        try:
            if (split_ch not in fraction) | (fraction.count(split_ch) > 1):
                raise ValueError
            x,y = fraction.split(split_ch)
            part = int(x)
            whole = int(y)
            if whole < part:
                raise ValueError
            return part / whole
        except (ValueError, ZeroDivisionError):
            pass


main()
