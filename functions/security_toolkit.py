# security_toolkit.py
# Importance: Checks ports, passwords, and PIN times.

MIN_LENGTH = 8


def border(width):
    """Print the top or bottom border of a box."""
    print("+" + "-" * (width + 2) + "+")


def show_box(text):
    """Display text inside a bordered box."""
    width = len(text)
    border(width)
    print(f"| {text} |")
    border(width)


def show_menu():
    """Display the main menu options."""
    print("SECURITY TOOLKIT")
    print("1. Check a port")
    print("2. Check a password")
    print("3. PIN guessing time")
    print("q. Quit")


def port_range(port):
    """Return the IANA range of a port or invalid."""
    if port < 0 or port > 65535:
        return "invalid"
    elif port <= 1023:
        return "system"
    elif port <= 49151:
        return "user"
    else:
        return "dynamic"


def check_port():
    """Ask for a port number and display its range in a box."""
    port = int(input("Port: "))
    kind = port_range(port)
    show_box(f"Port {port}: {kind}")


def password_problem(password, username):
    """Return the first password problem or an empty string."""
    if len(password) < MIN_LENGTH:
        return "too short (at least 8)"
    if password == username:
        return "same as the username"
    return ""


def check_password():
    """Ask for username and password and display the check result."""
    username = input("Username: ")
    password = input("Password: ")
    problem = password_problem(password, username)
    if problem:
        show_box(f"Rejected: {problem}")
    else:
        show_box("Password accepted")


def days_to_guess(digits, per_second):
    """Return whole days needed to try every PIN."""
    return (10 ** digits) // per_second // 86400


def check_pin():
    """Ask for PIN length and guess rate and display days needed."""
    digits = int(input("PIN digits: "))
    per_second = int(input("Guesses per second: "))
    days = days_to_guess(digits, per_second)
    show_box(f"{digits} digits: {days} days")


# show menu and count checks
show_menu()
checks_done = 0

while True:
    choice = input("Choice (1, 2, 3, or q): ")
    if choice == "q":
        break
    elif choice == "1":
        check_port()
        checks_done += 1
    elif choice == "2":
        check_password()
        checks_done += 1
    elif choice == "3":
        check_pin()
        checks_done += 1
    else:
        print("Unknown choice.")

# print total checks
show_box(f"Checks done: {checks_done}")

 # --- END OF PROGRAM ---