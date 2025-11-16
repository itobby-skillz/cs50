import random

while True:
    try:
        # if (not type(level) is int)
        level = int(input("Level: "))
        if level <= 0:
            # raise TypeError
            raise ValueError

        rnd = random.randint(1, level)

        guess = int(input("Guess: "))
        if guess < rnd:
            print("Too small!")
        elif guess > rnd:
            print("Too large!")
        else:
            print("Just right!")
            break

    except (ValueError, TypeError):
        pass
