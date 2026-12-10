# pin_tries.py
# Importance: Limits PIN tries to protect the account.

MAX_TRIES = 3
CORRECT_PIN = "2580"

tries = 0
while tries < MAX_TRIES:
    pin = input("PIN: ")
    tries += 1
    
    # stop if PIN is correct
    if pin == CORRECT_PIN:
        print("Access granted.")
        break
    else:
        print(f"Wrong PIN. Tries left: {MAX_TRIES - tries}")
        
        # block card after 3 wrong tries
        if tries == MAX_TRIES:
            print("Card blocked.")
