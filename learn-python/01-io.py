print('****************************************************************************************************')
print('io')

# input
user = input('Enter your name: ')

# output
word1 = 'Hello'
print(f"{word1}, {user}!")

import logging
logging.info(1) # info is below the default warning level; so this outputs nothing
logging.warning(1) # this will output
