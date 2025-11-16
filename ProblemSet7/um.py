import re


def main():
    print(count(input("Text: ")))


def count(s):
    if matches := re.findall(r"\b(um)\b", s, re.IGNORECASE):
        return len(matches)
    return 0


if __name__ == "__main__":
    main()
