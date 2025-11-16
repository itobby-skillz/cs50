months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]
space = " "
slash = "/"
dates = []
while True:
    try:
        date = input("Date: ").strip()
        if space in date:
            dates = date.split(space)  # MM/DD/YYYY
        elif slash in date:
            dates = date.split(slash)
        else:
            raise ValueError

        if len(dates) != 3:
            raise ValueError

        month = dates[0]
        day = dates[1]
        year = dates[2]

        if month.isnumeric() and day.isnumeric():
            dd = int(day)
            mm = int(month)
            if mm > 12 or dd > 31:
                raise ValueError

            print(f"{year}-{mm:02d}-{dd:02d}")
            break
        elif month.isalpha() and (month in months):
            dd = int(day[:-1])  # Remove last character (comma)
            if dd > 31:
                raise ValueError
            mm = months.index(month) + 1
            print(f"{year}-{mm:02d}-{dd:02d}")
            break

        else:
            raise ValueError
    except:
        pass
