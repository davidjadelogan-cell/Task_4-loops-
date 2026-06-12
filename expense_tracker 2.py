# this is a simple expense tracker that allows users to add their expenses and keep track of them and saves them in a list. they can view later 
# and also exit the app when they are done. 

print("Welcome to BLS Expense Tracker App.")
print("Please enter your details to track your expenses.")

expenses = []

while True:
    choice = input("\nEnter add to (start) expense tracking or (Exit) to exit: ").lower()

    if choice == "exit":
        print("Thank you for using BLS service")
        break

    if choice == "add":
        category = input("Enter the category of your expense: ")
        amount = input("Enter the amount of your expense: ")
        note = input("Enter a note for your expense: ")
        date = input("Enter the date of your expense (optional, press enter to skip): ")

        if amount.isdigit():
            amount = int (amount)
            expense = {
                        "category": category,
                        "amount": amount,
                        "note": note,
                        "date": date
               }

            expenses.append(expense)
            print("Expense added successfully.")

        else:
            print("Please enter the amount in numbers, please try again.")
    else:
        print("Invalid choice, please enter 'add' to start tracking or 'exit' to exit.")

print("\n Expenses summary\n")
total = 0
for expense in expenses:
    total += expense["amount"]

    for key, value in expense.items():
        print(f"{key.capitalize()}: {value}")
    print("\n")   

print(f"Total expenses: {total}")
            