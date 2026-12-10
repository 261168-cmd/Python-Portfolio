# fix_the_stats.py
# Importance: Fixes bugs in the code.

events = ["FAILED", "SUCCESS", "FAILED", "SUCCESS", "SUCCESS"]
minutes = [0, 30, 0, 15, 45]

# Bug 1: failed was set to 0 inside the loop -> Fix: moved it before the loop.
failed = 0
for event in events:
    if event == "FAILED":
        failed += 1
print(f"Failed logins: {failed}")

total = 0
count = 0
for value in minutes:
    if value > 0:
        total += value
        count += 1

# Bug 2: print was indented inside the loop -> Fix: moved it outside the loop.
# Bug 3: // gave an integer instead of 30.0 -> Fix: used / for float division.
print(f"Average session: {total / count} minutes")

# Bug 4: range(1, 4) stopped at 3 -> Fix: changed to range(1, 5) to include 4.
for level in range(1, 5):
    print(f"Level {level}")
