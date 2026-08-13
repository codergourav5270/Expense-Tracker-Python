


def adding_expenses(expensesList):
        amount = float(input("Enter the amount: "))
        date = input("Enter your money spending date: ")
        category = input("In which place you spend your money: Like(Food, Travel, Makeup, Books): ")
        description = input("some details about your things: ")

        expense = {
            "amount": amount,
            "date": date,
            "category": category,
            "description": description
        }

        expensesList.append(expense)

        print("\nDONE bro. Expense is added successfully!")