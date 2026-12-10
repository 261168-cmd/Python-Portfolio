# ip_check.py
# Importance: Checks if an IPv4 address is valid.

def is_valid_part(part):
    """Return True if part has only digits and is 255 or less."""
    return part.isdecimal() and int(part) <= 255


def ip_problem(address):
    """Return the first IPv4 problem, or an empty string."""
    if address.count(".") != 3:
        return "it needs exactly 3 dots."
    
    parts = address.split(".")
    for part in parts:
        if part == "":
            return "a part is empty."
        if not is_valid_part(part):
            return f"{part} is not a number from 0 to 255."
            
    return ""


# ask for IP address and print result
address = input("IPv4 address: ").strip()
problem = ip_problem(address)

if problem:
    print(f"Invalid: {problem}")
else:
    print(f"{address} is valid.")

    # --- END OF PROGRAM ---