# password_check.py
# Importance: Checks password length and makes sure it is not the username.


def long_enough(password, minimum=8):
    """Return True if password has at least minimum characters."""
    return len(password) >= minimum


def differs_from_username(password, username):
    """Return True if password is not equal to username."""
    return password != username


def password_ok(password, username):
    """Return True if password passes both checks."""
    return long_enough(password) and differs_from_username(password, username)


# ask for username and password, then check them
username = input("Username: ")
password = input("Password: ")

if password_ok(password, username):
    print("Password accepted.")
else:
    print("Password rejected.")


# --- END OF PROGRAM ---