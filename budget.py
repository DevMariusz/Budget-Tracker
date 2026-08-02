from tracker import BudgetTracker

def print_menu():
    print("\n---Budget Tracker---")
    print("1. Add an expense")
    print("2. View recent expenses")
    print("3. Summarize by category")
    print("4. Show total spent")
    print("5. View recent expenses by category")
    print("6. Quit")

def get_choice():
    return input("\nChoose an option (1-6): ").strip()

def add_expense_flow(tracker):
    try:
        amount= float(input("Amount:$ "))
    except ValueError:
        print("That doesn't look like a number. Let's try again next time.")
        return
    category = input("Category (e.g. food, rent, transit): ").strip()
    if not category:
        print("A category is required, Cancelled.")
        return
    description = input("Description (optional): ").strip()
    expense = tracker.add_expense(amount,category,description)
    print(f"Added: ${expense['amount']:.2f} in {expense['category']}")

def show_recent(tracker, category=""):
    recent = tracker.recent(10)
    if not recent:
        print("No expenses recorded yet.")
        return
    print(f"\nLast {len(recent)} expenses: ")
    for e in recent:
        description = f"---{e['description']}" if e['description'] else ""
        if category=="" or e['category'] == category:
            print(f" {e['date']} ${e['amount']:>8,.2f} [{e['category']}] {description}")

def show_summary(tracker):
    totals = tracker.summarize_by_category()
    if not totals:
        print("Nothing to summarize yet.")
        return
    print("\nSpending by category:")
    sorted_totals = sorted(totals.items(), key=lambda item: item[1], reverse=True)
    for category, total in sorted_totals:
        print(f" {category:20s} ${total:>10,.2f}")

def show_total(tracker):
    total = tracker.total_spent()
    print(f"\nTotal spent: ${total:,.2f} across {tracker.count} expenses.")

def get_categories(tracker):
    categories = tracker.get_categories()
    print("Available categories: ")
    for category in categories:
        print(category)

def main():
    tracker = BudgetTracker()
    print("\n")
    print(tracker)

    while True:
        print_menu()
        choice = get_choice()
        if choice == "1":
            add_expense_flow(tracker)
        elif choice == "2":
            show_recent(tracker)
        elif choice == "3":
            show_summary(tracker)
        elif choice == "4":
            show_total(tracker)
        elif choice == "5":
            get_categories(tracker)
            category = input("\nCategory to search: ").strip()
            show_recent(tracker, category)
        elif choice == "6":
            print("Goodbye.")
            break
        else:
            print(f"'{choice}' isn't a valid option.")

if __name__ == "__main__":
    main()
