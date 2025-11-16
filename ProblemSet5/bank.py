def main():
    greeting = input("Greeting: ").strip()
    print(value(f"${greeting}"))


def value(greeting):
    match greeting.lower():
        case g if g.startswith("hello"):
            return 0
        case g if g.startswith("h"):
            return 20
        case _:
            return 100


if __name__ == "__main__":
    main()
