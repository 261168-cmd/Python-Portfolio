# lock_tools.py
# Importance: Checks account lock status and tries left.


def is_locked(failed, max_tries=3):
    """Return True if failed is max_tries or more, else False."""
    return failed >= max_tries


def tries_left(failed, max_tries=3):
    """Return 0 if locked, else the number of tries left."""
    if is_locked(failed, max_tries):
        return 0
    return max_tries - failed


def status(failed):
    """Return the account status message."""
    if is_locked(failed):
        return "locked"
    return f"active ({tries_left(failed)} tries left)"


# test the functions
print(is_locked(2))
print(is_locked(3))
print(is_locked(3, 5))
print(tries_left(1))
print(tries_left(7))
print(status(1))
print(status(4))

# lock_tools.py
# Importance: Checks account lock status and tries left.


def is_locked(failed, max_tries=3):
    """Return True if failed is max_tries or more, else False."""
    return failed >= max_tries


def tries_left(failed, max_tries=3):
    """Return 0 if locked, else the number of tries left."""
    if is_locked(failed, max_tries):
        return 0
    return max_tries - failed


def status(failed):
    """Return the account status message."""
    if is_locked(failed):
        return "locked"
    return f"active ({tries_left(failed)} tries left)"


# test the functions
print(is_locked(2))
print(is_locked(3))
print(is_locked(3, 5))
print(tries_left(1))
print(tries_left(7))
print(status(1))
print(status(4))

# --- END OF PROGRAM ---