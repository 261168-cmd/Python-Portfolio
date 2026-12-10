# ip_counter.py
# Importance: Counts IPs and finds the top one.

def count_ips(ips):
    """Return a dictionary mapping each IP to its count."""
    counts = {}
    for ip in ips:
        counts[ip] = counts.get(ip, 0) + 1
    return counts


def most_frequent(counts):
    """Return a tuple (ip, count) for the most frequent IP."""
    top_ip = ""
    top_count = 0
    for ip in sorted(counts):
        if counts[ip] > top_count:
            top_ip = ip
            top_count = counts[ip]
    return top_ip, top_count


# get input
line = input("IP addresses: ").strip()
ips = line.split()

if not ips:
    print("No addresses.")
else:
    # count and print
    counts = count_ips(ips)
    print(f"Total: {len(ips)}")
    print(f"Unique: {len(counts)}")
    for ip in sorted(counts):
        print(f"{ip}: {counts[ip]}")
    best_ip, best_count = most_frequent(counts)
    print(f"Most frequent: {best_ip} ({best_count})")


# --- END OF PROGRAM ---