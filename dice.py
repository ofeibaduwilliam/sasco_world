import random, sys

def main():
    number_of_turns = 0
    while True:
        choice = input("Roll the dice? (y/n): ").lower().strip()
        final = []
        if choice == "y":
            try:
                no = int(input("How many dice do you want to roll? "))
            except ValueError:
                 continue
            else:
                for i in range(no):
                    final.append(random.randint(1,6))
                    number_of_turns += 1
                print(tuple(final))
                print(f"You have rolled the dice {number_of_turns} times.")
        elif choice == "n":
                sys.exit("Thanks for playing")
        else:
            print("Invalid input \n")
            continue 

                    

if __name__== "__main__":
    main()