import sys, time

def main():
    indent = 0
    increasing = True
    try:
        while True:
            print(" " * indent, end="")
            print("*******")
            time.sleep(0.1)
            if increasing == True:
                indent += 1
                if indent == 20:
                    increasing = False
            else:
                indent -= 1
                if indent == 0:
                    increasing = True
    except KeyboardInterrupt:
        sys.exit("You have chosen to exit")

if __name__ == "__main__":
    main()