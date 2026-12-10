# username_policy.py
# Importance: Checks if a new username follows the site rules.

MIN_LENGTH = 3
MAX_LENGTH = 12


def clean(username):
    """Return username stripped and in lowercase."""
    return username.strip().lower()


def bad_character(username):
    """Return the first invalid character, or an empty string."""
    for ch in username:
        if not (ch.isalnum() or ch == "_"):
            return ch
    return ""


def policy_problem(username):
    """Return the first username problem, or an empty string."""
    if len(username) < MIN_LENGTH or len(username) > MAX_LENGTH:
        return "length must be 3 to 12."
    if not username[0].isalpha():
        return "it must start with a letter."
    bad = bad_character(username)
    if bad:
        return f"the character {bad} is not allowed."
    return ""


# ask for new username, clean it, and check rules
raw_user = input("New username: ")
user = clean(raw_user)
problem = policy_problem(user)

if problem:
    print(f"Rejected [{user}]: {problem}")
else:
    print(f"Accepted [{user}].")


    # --- END OF PROGRAM ---

    