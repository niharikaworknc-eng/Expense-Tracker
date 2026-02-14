# Expense Tracker
# Author: Niharika
# Purpose: Simple program to track income, expenses, and balance with category

# taking input form user
income = input("Enter your income: ")
expense = input("Enter your expense: ")

# calculating Balance
balance = int(income) - int(expense)

# Expense category input
category = input("Enter expense category (food/rent/other): ")

# Final balance print
print("Your balance is", balance, "for category", category)

# Conditional message
if balance > 0:
    print("You saved money 👍")
else:
    print("You spent more than income ⚠️")
