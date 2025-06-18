import random, sys, json
from pathlib import Path

def display(w, l, t):
    print(f"Wins : {w}\nLosses : {l}\nTries: {t}")


def main():
    while True:
        path = Path("bscore.json")
        content = path.read_text()
        score = json.loads(content)
        wins = 0
        losses = 0
        tries = 0
        print("Welcome to the Number Guessing Game!\nYou have 10 chances to guess the number.")
        print("Select your difficulty")
        try:
            first = int(input("What is your lowest expected number? ").strip())
        except ValueError:
            print("Invalid input")
            continue
        else:
            try:
                last = int(input("What is your highest expected number? ").strip())
            except ValueError:
                print("Invalid input")
                continue
            else:
                number = random.randint(first, last)
                a = 0
                for i in range(10):
                    try:
                        a = int(input(f"Guess the number (between {first} and {last} inclusive):").strip())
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
                            wins += 1
                            content2 = json.dumps(tries)
                            score = json.loads(content)
                            if tries < score:
                                path.write_text(content2)
                                content = path.read_text()
                                score = json.loads(content)
                            display(wins, losses, tries)
                            print(f"Best score: {score}")
                            break
                again = input("Do you want to play again? (y/n)").lower().strip()
                if again == "y":
                    continue
                elif again == "n":
                    break
                else:
                    print("Invalid input. Exiting the programme")
                    break
                sys.exit("Come back soon")
        


if __name__ == "__main__":
    main()