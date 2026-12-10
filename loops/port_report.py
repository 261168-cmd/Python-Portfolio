# port_report.py
# Importance: Checks network port types.

start_port = int(input("Start port: "))
end_port = int(input("End port: "))

count = 0
# include end_port in the loop
for port in range(start_port, end_port + 1):
    count += 1
    
    # check port range
    if port <= 1023:
        print(f"{port}: system")
    elif port <= 49151:
        print(f"{port}: user")
    else:
        print(f"{port}: dynamic")

print(f"Ports checked: {count}")