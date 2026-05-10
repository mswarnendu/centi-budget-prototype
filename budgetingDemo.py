def main():
    startup = input(
        "Welcome to Cently, I'm your personal budgeting companion, Centi. Press Enter to continue.\n")
    spendingHistory = []
    consent = input(
        "Centi: First, I'd like to ask some questions to understand your budget. Press Enter to continue.\n")
    print("Centi: How much did you earn total this month?")
    income = (int)(input("Enter here in terms of USD (e.g. 3000): "))
    print("Centi: Now, tell me about your expenses. Press q after you state all your expenses in this month.")

    while True:
        print("\nCenti: Record one expense you made this month: ")
        expense = input("Enter here in terms of USD: ")

        if not expense.isdigit():
            break

        isNecessary = input("Centi: Was this expense nessecary? (y/n) ")
        print()

        spendingHistory.append({
            "necessity": isNecessary,
            "amount": int(expense)
        })

    print("Centi: Great! Here's a detailed view at all your expenses:\n")

    countUnessecary = 0
    totalSpending = 0

    for costs in spendingHistory:
        if costs["necessity"] == "n":
            countUnessecary += 1
        totalSpending += costs["amount"]

    print(f"Total income: {income}")
    print(f"Total spent: {totalSpending}")
    print(f"Unnessecary expenditures: {countUnessecary}")
    print(f"Total amount of expenditures: {len(spendingHistory)}\n")

    if income - totalSpending > 0:
        print(
            f"Centi: Your budget has a surplus of {income - totalSpending} USD this month.")
    else:
        print(
            f"Centi: Your budget has a deficit of {income - totalSpending} USD this month.")


if __name__ == "__main__":
    main()
