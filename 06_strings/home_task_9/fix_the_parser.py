# fix_the_parser.py
# Importance: Fixes 5 bugs in reading a log line.

LINE = "09:02 FAILED user=Admin ip=192.0.2.7"


def get_time(line):
    """Return the time: the first 5 characters."""
    # semantic error: 0:4 took only 4 letters
    # Fix: changed 0:4 to 0:5
    return line[0:5]


def get_user(line):
    """Return the user name in lowercase."""
    start = line.find("user=") + 5
    end = line.find(" ", start)
    user = line[start:end]
    # semantic error: user.lower() did not save the new text
    # Fix: saved it in user
    user = user.lower()
    return user


def is_failed(line):
    """Return True if the line reports a failed login."""
    # semantic error: looked for small letters failed
    # Fix: changed failed to FAILED
    return "FAILED" in line


def hide_first(user):
    """Return user with its first letter replaced by *."""
    # runtime error: cannot change one letter in a string
    # Fix: made a new string with * and the rest
    return "*" + user[1:]


print(f"Time: {get_time(LINE)}")
print(f"User: {get_user(LINE)}")
print(f"Failed: {is_failed(LINE)}")
print(f"Hidden: {hide_first('admin')}")
# runtime error: LINE.len() is wrong syntax
# Fix: used len(LINE)
print(f"Length: {len(LINE)}")

 # --- END OF PROGRAM ---