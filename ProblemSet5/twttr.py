def main():
    print(f"Output: {shorten(input("Input: ").strip())}")


def shorten(word):
    output = ""
    vowels = "aeiou"
    for letter in word:
        if letter.lower() not in vowels:
            output += letter
    return output


if __name__ == "__main__":
    main()
