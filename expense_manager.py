from helpers import load_expense, save_expense, is_text, is_positive
from utils import actual_date_and_time
from settings import FILE_PATH
from expense_summary import summarize_expenses

class ExpenseManager:
    def __init__(self, file_path=FILE_PATH):
        self.file_path = file_path

    def add_expense(self, args):
        '''Function to add new expenses'''
        id = 1 # ID to be used in case the json file does not exist
        data = load_expense(self.file_path)
        present_date = actual_date_and_time()

        if is_text(args) and is_positive(args, mode="amount"):

            if data:
                id = max(map(int, data.keys())) + 1
                data[str(id)] = {
                    "date": str(present_date),
                    "description": str(args.description),
                    "amount": str(args.amount)
                }
                save_expense(self.file_path, data)
                print(f"Expense added with id: ({id})")

            else:
                data[str(id)] = {
                    "date": str(present_date),
                    "description": str(args.description),
                    "amount": str(args.amount)
                }
                save_expense(self.file_path, data)
                print(f"Expense created with id: ({id})")

    def update_expense(self, args):
        '''Function to update expense'''
        data = load_expense(self.file_path)
        present_date = actual_date_and_time()

        if is_positive(args, mode="id") and is_text(args) and is_positive(args, mode="amount"):
            if data:
                if str(args.id) in data:
                    data[str(args.id)] = {
                        "date": str(present_date),
                        "description": str(args.description),
                        "amount": str(args.amount)
                    }
                    save_expense(self.file_path, data)
                    print(f"Expense updated with id: ({args.id})")
                else:
                    print(f"There are no expenses with this id: ({args.id})")
            else:
                print("There are no expenses to update")


    def delete_expense(self, args):
        '''Function to delete expense'''
        data = load_expense(self.file_path)

        if data:
            if is_positive(args, mode="id"):
                if str(args.id) in data:
                    del data[str(args.id)] # Delete expense
                    save_expense(self.file_path, data)
                    print(f"Expense successfully eliminated id: ({args.id})")
                else:
                    print(f"There are no expenses with the id: ({args.id})")        
        else:
            print("There are no expenses to delete")
    
    def list_expenses(self):
        '''Function to list all expenses'''
        data = load_expense(self.file_path)

        if data: 
            # We display the expenses with customized formatting with colors (ANSI Escape Codes)
            print(f"{'ID':<3} {'Date':<12} {'Description':<16} {'Amount':<6}")
            print("-" * 48)
            for key, value in data.items():
                print(f"{key:<3} {value.get('date',''):<12} {value.get('description',''):<16} {value.get('amount',''):<6}")
        else:
            print("There are no expenses to show")

    def summary_expense(self, month=None):
        data = load_expense(self.file_path)
        if not data:
            print("There are no expenses to summary")
            return
        try:
            result = summarize_expenses(data, month=month)
            print(f"{result['label']}: {result['total']}")
        except ValueError:
            print("Enter a valid month")

    def summary_expense_for_month(self, args):
        # Mantém compatibilidade com expense_tracker.py
        self.summary_expense(month=args.month)