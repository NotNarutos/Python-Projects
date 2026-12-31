import random
import string


def make_password(length):
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ""

    for _ in range(length):
        password += random.choice(characters)

    return password


def main():
    print("=== Password Generator ===")
    try:
        length = int(input("Password length (at least 8): "))
        if length < 8:
            print("Choose a length of at least 8 characters.")
            return
    except ValueError:
        print("Please enter a whole number.")
        return

    print("Generated password:", make_password(length))
    print("Learning demo only: do not use this for important accounts.")


if __name__ == "__main__":
    main()
