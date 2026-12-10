# port_book.py
# Importance: Checks port services and saves unknown ports.

SERVICES = {22: "ssh", 25: "smtp", 53: "dns", 80: "http", 443: "https"}


def describe(port):
    """Return the service name for port, or unknown."""
    return SERVICES.get(port, "unknown")


known = []
unknown = []

# read ports
while True:
    entry = input("Port (or done): ").strip()
    if entry == "done":
        break
    if not entry.isdecimal():
        print("Not a number.")
        continue
    port = int(entry)
    name = describe(port)
    print(f"{port}: {name}")
    
    # save port
    if name == "unknown":
        unknown.append(port)
    else:
        known.append(port)

print(f"Known: {len(known)}, Unknown: {len(unknown)}")
print(f"Unknown ports: {sorted(unknown)}")

# ioc_tracker.py
# Importance: Find failed logins and blocked IPs.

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

# functions to get and count data
def failed_events():
    """Return a list of all FAILED event tuples in LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed

def count_by_ip(events):
    """Return a dictionary mapping each IP in events to its count."""
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def users_of(events):
    """Return a set of all user names in events."""
    users = set()
    for event in events:
        users.add(event[2])
    return users

def group_by_user(events):
    """Return a dictionary mapping each user to a list of IPs."""
    by_user = {}
    for event in events:
        user = event[2]
        ip = event[3]
        if user not in by_user:
            by_user[user] = []
        by_user[user].append(ip)
    return by_user

def top_ip(counts):
    """Return a tuple (ip, count) with the largest count in sorted order."""
    top = ""
    most = 0
    for ip in sorted(counts):
        if counts[ip] > most:
            top, most = ip, counts[ip]
    return top, most

# functions to print reports
def show_summary():
    """Display summary statistics for all events and failed events."""
    failed = failed_events()
    all_ips = count_by_ip(LOG)
    failed_users = sorted(users_of(failed))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print("Users with failures:", ", ".join(failed_users))

def show_counts():
    """Display failed login counts per IP with alerts and top IP."""
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    top, most = top_ip(counts)
    print(f"Top: {top} ({most})")

def show_user(user):
    """Display failure count and unique IPs for a given user."""
    target = user.strip().lower()
    failed = failed_events()
    by_user = group_by_user(failed)
    if target not in by_user:
        print(f"No failures for {target}.")
    else:
        ips = by_user[target]
        unique_ips = sorted(set(ips))
        print(f"{target}: {len(ips)} failures from {', '.join(unique_ips)}")

def show_blocked():
    """Display block-listed IPs that appear in LOG."""
    seen = set(count_by_ip(LOG))
    blocked_seen = sorted(seen & BLOCKLIST)
    print("Block-listed IPs seen:", ", ".join(blocked_seen))

def watch(ip):
    """Add an IP to the watchlist and display its event count."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        all_counts = count_by_ip(LOG)
        print(f"Watching {ip}: {all_counts.get(ip, 0)} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))

def show_menu():
    """Display the main menu options."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")

# show menu and ask user
show_menu()

while True:
    choice = input("Choice: ").strip().lower()
    if choice == "q":
        print("Bye.")
        break
    elif choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        user = input("User: ")
        show_user(user)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)
    else:
        print("Unknown choice.")

# ioc_tracker.py
# Importance: Find failed logins and blocked IPs.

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

# functions to get and count data
def failed_events():
    """Return a list of all FAILED event tuples in LOG."""
    failed = []
    for event in LOG:
        if event[1] == "FAILED":
            failed.append(event)
    return failed

def count_by_ip(events):
    """Return a dictionary mapping each IP in events to its count."""
    counts = {}
    for event in events:
        ip = event[3]
        counts[ip] = counts.get(ip, 0) + 1
    return counts

def users_of(events):
    """Return a set of all user names in events."""
    users = set()
    for event in events:
        users.add(event[2])
    return users

def group_by_user(events):
    """Return a dictionary mapping each user to a list of IPs."""
    by_user = {}
    for event in events:
        user = event[2]
        ip = event[3]
        if user not in by_user:
            by_user[user] = []
        by_user[user].append(ip)
    return by_user

def top_ip(counts):
    """Return a tuple (ip, count) with the largest count in sorted order."""
    top = ""
    most = 0
    for ip in sorted(counts):
        if counts[ip] > most:
            top, most = ip, counts[ip]
    return top, most

# functions to print reports
def show_summary():
    """Display summary statistics for all events and failed events."""
    failed = failed_events()
    all_ips = count_by_ip(LOG)
    failed_users = sorted(users_of(failed))
    print(f"Events: {len(LOG)}")
    print(f"Failed: {len(failed)}")
    print(f"Unique IPs: {len(all_ips)}")
    print("Users with failures:", ", ".join(failed_users))

def show_counts():
    """Display failed login counts per IP with alerts and top IP."""
    failed = failed_events()
    counts = count_by_ip(failed)
    for ip in sorted(counts):
        if counts[ip] >= ALERT_LIMIT:
            print(f"{ip}: {counts[ip]} ALERT")
        else:
            print(f"{ip}: {counts[ip]}")
    top, most = top_ip(counts)
    print(f"Top: {top} ({most})")

def show_user(user):
    """Display failure count and unique IPs for a given user."""
    target = user.strip().lower()
    failed = failed_events()
    by_user = group_by_user(failed)
    if target not in by_user:
        print(f"No failures for {target}.")
    else:
        ips = by_user[target]
        unique_ips = sorted(set(ips))
        print(f"{target}: {len(ips)} failures from {', '.join(unique_ips)}")

def show_blocked():
    """Display block-listed IPs that appear in LOG."""
    seen = set(count_by_ip(LOG))
    blocked_seen = sorted(seen & BLOCKLIST)
    print("Block-listed IPs seen:", ", ".join(blocked_seen))

def watch(ip):
    """Add an IP to the watchlist and display its event count."""
    if ip in watchlist:
        print("Already watched.")
    else:
        watchlist.add(ip)
        all_counts = count_by_ip(LOG)
        print(f"Watching {ip}: {all_counts.get(ip, 0)} events")
    print("Watchlist:", ", ".join(sorted(watchlist)))

def show_menu():
    """Display the main menu options."""
    print("IOC TRACKER")
    print("1. Summary")
    print("2. Failures by IP")
    print("3. Look up a user")
    print("4. Block-list check")
    print("5. Watch an IP")
    print("q. Quit")

# show menu and ask user
show_menu()

while True:
    choice = input("Choice: ").strip().lower()
    if choice == "q":
        print("Bye.")
        break
    elif choice == "1":
        show_summary()
    elif choice == "2":
        show_counts()
    elif choice == "3":
        user = input("User: ")
        show_user(user)
    elif choice == "4":
        show_blocked()
    elif choice == "5":
        ip = input("IP: ").strip()
        watch(ip)
    else:
        print("Unknown choice.")

# --- END OF PROGRAM ---