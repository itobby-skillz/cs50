import re
import sys


def main():
    print(validate(input("IPv4 Address: ").strip()))


def validate(ip):
    try:
        matches = re.search(r"(.*)\.(.*)\.(.*)\.(.*)", ip)
        if matches:
            a, b, c, d = matches.groups()
            return (
                0 <= int(a) < 256 and
                0 <= int(b) < 256 and
                0 <= int(c) < 256 and
                0 <= int(d) < 256)
    except ValueError:
        return False
    return False


if __name__ == "__main__":
    main()
