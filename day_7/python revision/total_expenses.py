expenses = [
    {"category":"food","amount": 150},
    {"category":"transport","amount": 80},
    {"category":"shopping","amount": 500}
]
total = 0
for expense in expenses:
    total += expense["amount"]

print(f"total expenses are : {total}")    

#new feature add
budget = 5000
total_expenses = 3500

remaining = budget - total_expenses

print(f"Remaining budget: ₹{remaining}")