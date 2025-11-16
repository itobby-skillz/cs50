def main():
    t = input("What time is it? ").strip()
    ct = convert(t)

    if 7 <= ct <= 8:
        print("breakfast time")
    elif 12 <= ct <= 13:
        print("lunch time")
    elif 18 <= ct <= 19:
        print("dinner time")


def convert(time):
    hours, m = time.split(":")

    # if str(m).endswith(".m."):
    #     minute_split = m.split(" ")
    #     minutes = minute_split[0]
    #     if minute_split[1] == "p.m.":
    #         hours += 12
    # else:
    minutes = m

    minutes = 0 if int(minutes) == 0 else int(minutes) / 60
    return float(hours) + minutes


if __name__ == "__main__":
    main()
