import argparse
import json

FILE = "expenses.json"


def load_expenses():
    try:
        with open(FILE) as f:
            return json.load(f)
    except FileNotFoundError:
        return []


def save_expenses(expenses):
    with open(FILE, "w") as f:
        json.dump(expenses, f, indent=2)


def add_expense(amount, category):
    expenses = load_expenses()
    expenses.append({"amount": amount, "category": category})
    save_expenses(expenses)
    print(f"Added {amount} under {category}")


def list_expenses():
    expenses = load_expenses()
    if not expenses:
        print("no expenses yet")
        return
    for expense in expenses:
        print(expense["amount"], expense["category"])


def main():
    parser = argparse.ArgumentParser(description="Simple expense tracker")
    subparsers = parser.add_subparsers(dest="command", required=True)

    add_parser = subparsers.add_parser("add", help="Add an expense")
    add_parser.add_argument("amount", type=float)
    add_parser.add_argument("category")

    subparsers.add_parser("list", help="List all expenses")

    args = parser.parse_args()

    if args.command == "add":
        add_expense(args.amount, args.category)
    elif args.command == "list":
        list_expenses()


if __name__ == "__main__":
    main()