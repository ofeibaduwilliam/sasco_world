import logging
# logging.disable(logging.CRITICAL), this disables all the logging stuff
logging.basicConfig(filename="loggerlog.txt", level=logging.DEBUG, format=' %(asctime)s -  %(levelname)s -  %(message)s')
logging.debug('Start of program')

def factorial(n):
    logging.debug(f'Start of fatorial ({n})')
    total = 1
    for i in range(n+1):
        total *= 1
        logging.debug(f'i is {i}, total is {total}')
    logging.debug(f"End of factorial ({n})")
    return total

print(factorial(5))
logging.debug("End of program")
        