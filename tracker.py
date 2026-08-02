from pathlib import Path
import json
from datetime import datetime

#build class, init, methods: save and load data, send file name to init
#import Path for file saving location
#create list for items to save
#run load method in init
#load method, check if file exists,open file, import json, load data to list, print that data was loaded
#if file doesn't exist reset list for items to save to an empty list
#save method, open file using "w", jason.dump to save data
#build add expense method, items that need to be passed in: amount, category,description. pass into a dictionary
#import datetime if needed
#append dictionary item into list of items to save

class BudgetTracker:
    '''this class has a load and save method - saves list to json file. add expenses using add_expense(amount,category,description).
    Use recent to return the top 10 most recent expenses. can use summarize_by_category or total_spent. use count property to get number of expenses saved'''
    def __init__(self, data_file="budget_data.json"):
        self.data_file = Path(data_file)
        self.expenses = []
        self.load()

    def __str__(self):
        return f"BudgetTracker: {self.count} expenses, ${self.total_spent():,.2f} total"
        
    def load(self):
        '''checks if json file exists'''
        if self.data_file.exists():
            with open(self.data_file) as f:
                self.expenses = json.load(f)
            print(f"Loaded {len(self.expenses)} expenses.")
        else:
            self.expenses = []
        
    def save(self):
        '''saves list to json file'''
        with open(self.data_file, "w") as f:
            json.dump(self.expenses,f,indent=2)

    def add_expense(self,amount,category,description=""):
        '''send amount, category, description(optional) to save - returns dictionary item entered'''
        #add a check if amount is a float?
        expense = {
            "date": datetime.now().strftime("%Y-%m-%d"),
            "amount": round(amount,2),
            "category": category.lower().strip(),
            "description": description.strip()
        }
        self.expenses.append(expense)
        self.save()
        return expense

    def recent(self, count=10):
        '''send in how many of the most recent expenses you want to see'''
        return self.expenses[-count:]

    def summarize_by_category(self):
        '''get totals for each category'''
        totals = {}
        for expense in self.expenses:
            category = expense["category"]
            totals[category] = totals.get(category,0)+expense["amount"]
        return totals

    def get_categories(self):
        '''get list of saved categories'''
        categories = []
        for expense in self.expenses:
            if expense['category'] not in categories:
                categories.append(expense['category'])
        return categories

    def total_spent(self):
        '''returns the sum of all expenses'''
        return sum(e["amount"] for e in self.expenses)

    @property
    def count(self):
        return len(self.expenses)