name = input("Enter Name Here:")
income = float(input("Enter Income Here:"))
rent = float(input("Enter Rent Amount:"))
car_payment = float(input("Enter Car Payment:"))
groceries = float(input("Enter Grocery Amount"))
utilities = float(input("Enter Utilities"))

# --- Calculations ---
total_expenses = rent + car_payment + groceries + utilities
savings = income - total_expenses

# --- Output ---
print("\n--- Monthly Finance Summary ---")
print(f"Hello {name}!")
print(f"Total monthly income: ${income}")
print(f"Total monthly expenses: ${total_expenses}")
print(f"Estimated monthly savings: ${savings}")

# -- Message -- 
if savings < 0:
    print("Warning you are spending more than your income!")
elif savings < income *.2:
    print("You are saving less than 20 percent of your income.")
else: print("Great job your saving a healthy portion of your income")