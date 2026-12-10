# fix_the_accounts.py
# Importance: Fixes 5 bugs in the account report.

EVENTS = [("sara", "OK"), ("admin", "FAILED"), ("root", "FAILED"),
          ("admin", "FAILED"), ("sara", "FAILED"), ("admin", "OK"),
          ("omar", "OK")]


def count_failures(events):
    """Return a dictionary: user -> number of failed logins."""
    # semantic error: counts was reset inside the loop
    # Fix: moved counts before the loop
    counts = {}
    for user, status in events:
        if status == "FAILED":
            # runtime error: counts[user] gave KeyError for new users
            # Fix: used counts.get(user, 0) + 1
            counts[user] = counts.get(user, 0) + 1
    return counts


def locked_users(counts, limit=2):
    """Return a sorted list of users with at least limit failures."""
    locked = []
    for user in counts:
        # semantic error: > missed users with 2 failures
        # Fix: changed > to >=
        if counts[user] >= limit:
            locked.append(user)
    # runtime error: locked.sort() returned None
    # Fix: used sorted(locked)
    return sorted(locked)


def all_users(events):
    """Return the set of every user in events."""
    users = set()
    for event in events:
        # semantic error: event[1] took status instead of user
        # Fix: changed event[1] to event[0]
        users.add(event[0])
    return users


# print report
counts = count_failures(EVENTS)
for user in sorted(counts):
    print(f"{user}: {counts[user]} failed")
print("Locked:", ", ".join(locked_users(counts)))
users = all_users(EVENTS)
print("Users:", len(users))
print("Never failed:", ", ".join(sorted(users - set(counts))))

# --- END OF PROGRAM ---
