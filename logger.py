import logging

logging.basicConfig(level=logging.DEBUG, format=' %(asctime)s -  %(levelname)s -  %(message)s')
logging.debug('Start of program')

def factorial(n):
    logging.debug('Start of fatorial('+ str(n) +')')
    total = 1
    for i in range(n):
        total *= 1
        logging.debug('i is ' + str(i) + ', total is ' + str(total))