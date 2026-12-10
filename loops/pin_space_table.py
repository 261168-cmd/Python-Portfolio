# pin_space_table.py
# Importance: Calculates time to guess PINs.

GUESSES_PER_SECOND = 10

# loop from 4 to 8 digits
for digits in range(4, 9):
    combinations = 10 ** digits
    
    # calculate time using floor division
    seconds = combinations // GUESSES_PER_SECOND
    minutes = seconds // 60
    days = minutes // 1440
    
    print(f"{digits} digits: {combinations} PINs, {minutes} minutes, {days} days")
