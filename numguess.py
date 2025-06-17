import random, sys

def display(w, l, t):
    print(f"Wins : {w}\nLosses : {l}\nTies: {t}")


def main():
    wins = 0
    losses = 0
    ties = 0
    tries = 0
    print("Welcome to the Number Guessing Game!")
    print("Select your difficulty")
    first = int(input("What is your lowest expected number? ").strip())
    last = int(input("What is your highest expected number? ").strip())
    number = random.randint(first, last)
    a = 0
    while a != number:
        a = int(input("Guess the number (between 1 and 100 inclusive):").strip())
        if a > number:
            print("Too high!, try again.")
            tries += 1
            continue
        elif a < number:
            print("Too low!, try again.")
            tries += 1
            continue
        else:
            print("Congratulations, you guessed the right number.")
            tries += 1
            display(wins, losses, ties)


if __name__ == "__main__":
    main()