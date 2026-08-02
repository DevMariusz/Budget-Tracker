# Budget Tracker  
A small personal expense tracker with JSON persistence. Built as part of a 30-day Python crash course.

## Features
​•​      Record expenses with date, amount, category, and description
​•​      Persistent storage in JSON — expenses survive between runs
​•​      View recent expenses
​•​      Summarize spending by category (sorted by amount)
​•​      See total spent across all recorded expenses 

## Usage  
python budget.py
Expenses are saved to `budget_data.json` in the current directory. 
The file is created automatically on first run. 

## Design notes
​•​      The `BudgetTracker` class in `tracker.py` owns all data and persistence.
​•​      The `budget.py` script is the interactive interface.
​•​      Categories are normalized to lowercase so "Food" and "food" are treated the same.
​•​      Saves happen after every add, plus on explicit save. No data lost on unexpected exit. 

## Tech
​•​      Python 3.12
​•​      No third-party dependencies (uses only the standard library)
