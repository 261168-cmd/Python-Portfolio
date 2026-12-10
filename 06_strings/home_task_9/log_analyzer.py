# log_analyzer.py
# Importance: Checks login logs, searches text, and hides usernames.

ALERT_LIMIT = 3

LOG = """09:01 OK user=sara ip=192.0.2.5
09:02 FAILED user=admin ip=192.0.2.7
09:02 FAILED user=admin ip=192.0.2.7
09:03 FAILED user=root ip=192.0.2.7
09:04 OK user=omar ip=198.51.100.4
09:06 FAILED user=Sara ip=203.0.113.9
09:07 FAILED user=test ip=192.0.2.7
09:09 OK user=admin ip=192.0.2.5
09:12 FAILED user=guest ip=203.0.113.9
09:15 OK user=lina ip=198.51.100.8"""


def get_field(line, name):
    """Return the value after name=, or an empty string."""
    start = line.find(name + "=")
    if start == -1:
        return ""
    start += len(name) + 1
    end = line.find(" ", start)
    if end == -1:
        return line[start:]
    return line[start:end]


def get_status(line):
    """Return the second word of the line: OK or FAILED."""
    words = line.split()
    return words[1]


def count_status(status):
    """Return how many lines of LOG have this status."""
    count = 0
    for line in LOG.splitlines():
        if get_status(line) == status:
            count += 1
    return count


def show_summary():
    """Display total lines, failed count, and OK count."""
    lines = LOG.splitlines()
    print(f"Lines: {len(lines)}")
    print(f"Failed: {count_status('FAILED')}")
    print(f"OK: {count_status('OK')}")


def search(keyword):
    """Display matching lines with line numbers and total matches."""
    matches = 0
    number = 0
    target = keyword.lower()
    for line in LOG.splitlines():
        number += 1
        if target in line.lower():
            print(f"{number}: {line}")
            matches += 1
    print(f"Matches: {matches}")


def ip_report(ip):
    """Display failed logins from ip and alert if 3 or more."""
    failed_count = 0
    for line in LOG.splitlines():
        if get_status(line) == "FAILED" and get_field(line, "ip") == ip:
            time = line[:5]
            user = get_field(line, "user")
            print(f"{time} {user}")
            failed_count += 1
    print(f"Failed logins from {ip}: {failed_count}")
    if failed_count >= ALERT_LIMIT:
        print("ALERT: possible password guessing.")


def mask(word):
    """Return word with middle letters replaced by *, or * if 2 or fewer."""
    if len(word) <= 2:
        return "*"
    stars = "*" * (len(word) - 2)
    return word[0] + stars + word[-1]


def show_masked():
    """Display the whole LOG with every user name masked."""
    for line in LOG.splitlines():
        user = get_field(line, "user")
        masked_user = mask(user)
        new_line = line.replace(f"user={user}", f"user={masked_user}")
        print(new_line)


def show_menu():
    """Display the main menu options."""
    print("AUTH LOG ANALYZER")
    print("1. Summary")
    print("2. Search")
    print("3. IP report")
    print("4. Masked log")
    print("q. Quit")


# show menu and ask for user choice
show_menu()

while True:
    choice = input("Choice: ").strip().lower()
    if choice == "q":
        print("Bye.")
        break
    elif choice == "1":
        show_summary()
    elif choice == "2":
        keyword = input("Keyword: ")
        search(keyword)
    elif choice == "3":
        ip = input("IP: ").strip()
        ip_report(ip)
    elif choice == "4":
        show_masked()
    else:
        print("Unknown choice.")


 # --- END OF PROGRAM ---