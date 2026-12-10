# ioc_tracker.py
# Importance: Tracks failed logins and blocked IPs in the log.

ALERT_LIMIT = 3
LOG = [
    ("09:01", "OK", "sara", "192.0.2.5"),
    ("09:02", "FAILED", "admin", "192.0.2.7"),
    ("09:03", "FAILED", "root", "192.0.2.7"),
    ("09:04", "FAILED", "admin", "203.0.113.9"),
    ("09:05", "OK", "omar", "198.51.100.4"),
    ("09:06", "FAILED", "admin", "192.0.2.7"),
    ("09:07", "FAILED", "sara", "198.51.100.4"),
    ("09:08", "OK", "lina", "192.0.2.5"),
    ("09:09", "FAILED", "root", "203.0.113.9"),
    ("09:10", "FAILED", "guest", "192.0.2.7"),
]
BLOCKLIST = {"203.0.113.9", "198.51.100.66"}
watchlist = set()


# Step 1: get failed events
def failed_events():
    """Return a list of the FAILED tuples in LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed


# Step 2: count events for each IP
def count_by_ip(events):
    """Return a dictionary: IP address -> number of events."""
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts


# Step 3: get unique usernames
def users_of(events):
    """Return the set of user names in events."""
    users = set()
    for event in events:
        users.add(event[2])
    return users


# Step 4: group IPs by username
def group_by_user(events):
    """Return a dictionary: user -> list of IP addresses."""
    by_user = {}
    for event in events:
        user = event[2]
        ip = event[3]
        if user not in by_user:
            by_user[user] = []
        by_user[user].append(ip)
    return by_user


# Step 5: find the IP with the highest count
def top_ip(counts):
    """Return a tuple (ip, count) with the largest count."""
    top = ""
    most = 0
    for ip in sorted(counts):
        if counts[ip] > most:
            top, most = ip, counts[ip]
    return top, most


# Step 6: print overall summary
def show_summary():
    """Display the numbers of events, failures, IPs, and users."""
    failed = failed_events()
    all_ips = count_by_ip(LOG)
    failed_users = sorted(users_of(failed))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print("Users with failures:", ", ".join(failed_users))


# Step 7: print failure count per IP
def show_counts():
    """Display the failures of each IP and the top IP."""
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    top, most = top_ip(counts)
    print(f"Top: {top} ({most})")


# Step 8: print failures for a specific user
def show_user(user):
    """Display the failures of one user and the IPs used."""
    target = user.strip().lower()
    failed = failed_events()
    by_user = group_by_user(failed)
    if target not in by_user:
        print(f"No failures for {target}.")
    else:
        ips = by_user[target]
        unique_ips = sorted(set(ips))
        print(f"{target}: {len(ips)} failures from {', '.join(unique_ips)}")


# Step 9: check for blocked IPs in the log
def show_blocked():
    """Display the block-listed IPs that appear in LOG."""
    seen = set(count_by_ip(LOG))
    blocked_seen = sorted(seen & BLOCKLIST)
    print("Block-listed IPs seen:", ", ".join(blocked_seen))


# Step 10: add IP to watchlist
def watch(ip):
    """Add ip to the watchlist and display how often it appears."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        all_counts = count_by_ip(LOG)
        print(f"Watching {ip}: {all_counts.get(ip, 0)} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))


# Step 11: display menu options
def show_menu():
    """Display the menu."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")


# MAIN PROGRAM
show_menu()
choice = input("Choice: ").strip().lower()
while choice != "q":
    if choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        show_user(input("User: ").strip().lower())
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        watch(input("IP: ").strip())
    else:
        print("Unknown choice.")
    choice = input("Choice: ").strip().lower()
print("Bye.")


# --- END OF PROGRAM ---