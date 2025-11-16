def main():
    converted = convert(input("Enter something: "))
    print(converted)


def convert(s):
    return s.replace(":)", "🙂").replace(":(", "🙁")


main()
