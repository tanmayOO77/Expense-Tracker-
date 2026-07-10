total = 0
count = 0

print("=== Expense Tracker ===")
print("Enter your expenses one at a time.")
print("Type 'quit' when you're done.\n")

while True:
    entry = input("Enter expense amount (or 'quit'): ").strip()

    if entry.lower() == "quit":
        break

    try:
        expense = float(entry)
    except ValueError:
        print("That's not a valid number, try again.\n")
        continue

    if expense < 0:
        print("Expense can't be negative.\n")
        continue

    total += expense
    count += 1
    print(f"Added {expense:.2f} | Total so far: {total:.2f}\n")

print("-" * 30)
print(f"Transactions: {count}")
print(f"Final Total Spent: {total:.2f}")
print("-" * 30)
