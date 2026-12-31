import random


def main():
    secret_number = random.randint(1, 100)
    attempts = 7

    print("=== Number Guessing Game ===")
    print("I picked a number from 1 to 100. You have 7 attempts.")

    for attempt in range(1, attempts + 1):
        try:
            guess = int(input("Your guess: "))
        except ValueError:
            print("Enter a whole number.")
            continue

        if guess == secret_number:
            print("You got it! Nice work.")
            break
        elif guess < secret_number:
            print("Too low.")
        else:
            print("Too high.")

        print("Attempts left:", attempts - attempt)
    else:
        print("The number was", secret_number)


if __name__ == "__main__":
    main()
