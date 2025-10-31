def calculate_budget():
    # Ask for monthly income
    income = float(input("Enter your monthly income: $"))
    
    # Ask for 3 expenses
    rent = float(input("Enter your rent expense: $"))
    food = float(input("Enter your food expense: $"))
    entertainment = float(input("Enter your entertainment expense: $"))
    
    # Calculate totals
    total_expenses = rent + food + entertainment
    remaining = income - total_expenses
    
    
    print("\n Budget Summary ")
    print(f"Monthly Income:       ${income:.2f}")
    print(f"Total Expenses:       ${total_expenses:.2f}")
    print(f"Remaining Balance:    ${remaining:.2f}")
    
  
    if remaining < 0:
        print(" You're overspending! Stop it!")
    elif remaining < 100:
        print(" Your budget is tight. Be careful with spending. Chill out!")
    else:
        print(" Great job! You have money left over! Save up or grab a treat!.")
        

# Call the function
calculate_budget()
