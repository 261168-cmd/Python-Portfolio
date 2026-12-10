# fix_the_functions.py
# Importance: Fixes bugs in the login report functions.


def print_header():
    """Display the report header."""
    print("=" * 30)
    print("LOGIN REPORT")
    print("=" * 30)


# runtime error: called print_header() before def
# Fix: moved it after def
print_header()


def lock_minutes(failed, minutes=15):
    """Return failed * minutes if failed >= 3, else 0."""
    # semantic error: always returned 0
    # Fix: return total if failed >= 3
    if failed >= 3:
        total = failed * minutes
        return total
    return 0


def login_line(username, failed):
    """Return one line of the report."""
    minutes = lock_minutes(failed)
    return f"{username}: {failed} failed, locked {minutes} min"


# runtime error: used wrong name user
# Fix: changed user to username
print(login_line(username="sara", failed=4))

# semantic error: called function without print
# Fix: added print()
print(login_line("omar", 1))

# --- END OF PROGRAM ---