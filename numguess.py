import random, sys, json
from pathlib import Path

def display(w, l, t):
    print(f"Wins : {w}\nLosses : {l}\nTries: {t}")


def main():
    path = Path("bscore.json")
    content = path.read_text()
    score = json.loads(content)
    wins = 0
    losses = 0
    tries = 0
    print("Welcome to the Number Guessing Game!\nYou have 10 chances to guess the number.")
    print("Select your difficulty")
    first = int(input("What is your lowest expected number? ").strip())
    last = int(input("What is your highest expected number? ").strip())
    number = random.randint(first, last)
    a = 0
    for i in range(10):
        try:
            a = int(input("Guess the number (between 1 and 100 inclusive):").strip())
        except ValueError:
            print("Invalid input. Minus one try")
        else:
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
                content = json.dumps(tries)
                if tries < score:
                    path.write_text(content)
                display(wins, losses, tries)
                print(f"Best score: {score}")
        


if __name__ == "__main__":
    main()