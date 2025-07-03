import sys, random, cowsay

def display(w, l, t):
    print(f"Wins : {w}\nLosses : {l}\nTies: {t}")
def main():
    choices = ["r", "p", "s"]
    while True:
       
        print("Welcome to Rock, Paper, Scissors!")
        print("Select and option to continue.")
        print("1. Single player\n2. Two players")
        g = input(">").strip()
        if g == "1":
            while True:
                wins = 0
                losses = 0
                ties = 0
                print("In single player mode, you have three trie to beat the computer")
                for _ in range(3):
                    cont = random.choice(choices)
                    print(f"You have {wins} wins, {losses} losses and {ties} ties.")
                    print("Enter (r)ock, (p)aper or (s)cissors. Else enter q to quit.")
                    choice = input(">")
                    if choice.strip().lower() == 'q':
                        sys.exit("See you soon")
                    elif choice not in choices:
                        print("Invalid choice")
                        continue
                    elif choice.strip().lower() == cont:
                        print("It is a tie")
                        ties += 1
                    elif (choice.strip().lower() == "r" and cont == "s") or (choice.strip().lower() == "s" and cont == "p") or (choice.strip().lower() == "p" and cont == "r"):
                        print("You win")
                        wins +=1
                    elif (choice.strip().lower() == "r" and cont == "p") or (choice.strip().lower() == "s" and cont == "r") or (choice.strip().lower() == "p" and cont == "s"):
                        print("You lose")
                        losses += 1
                if wins > losses:
                    cowsay.cow("You won this round")
                else:
                    cowsay.trex("You lost this round")
                say = input("Do you want to play again? (y/n)").lower().strip()
                if say == "y":
                    continue
                if say == "n":
                    sys.exit("\nSee you soon")


                    

        elif g == "2":
            ...
        else:
            sys.exit("Why do you want to break the game? Leave!")




if __name__ == "__main__":
    main()