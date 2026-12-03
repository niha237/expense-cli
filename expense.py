import argparse

def add_expense(amount,category):
    print(f"Added {amount} under {category}")
    
def list_expenses():
    print("no expenses yet")
    
def main():
    parser = argparse.ArgumentParser(description="simple expense tracke")
    subparsers = parser.add_subparsers(dest="command", required=True)
    
    add_parser = subparsers.add_parser("add", help="Add an expense")
    add_parser.add_argument("amount",type =float)
    add_parser.add_argument("category") 
    
    subparsers.add_parser("list", help="list all expenses")
    
    args = parser.parse_args()
    
    if args.command == "add":
        add_expense(args.amount, args.category)
    elif args.command == "list":
        list_expenses()
        
if __name__ == "__main__":
        main()    
       
    