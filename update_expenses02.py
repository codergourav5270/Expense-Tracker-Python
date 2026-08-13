def update_expenses(expensesList):
        if len(expensesList) == 0:
            print("No Expenses Available to Update.")

        else:
            print("===== ALL EXPENSES =====")

        count = 1
        for eachKharcha in expensesList:
            print(
                f"{count}. "
                f"Amount: {eachKharcha['amount']}, "
                f"Date: {eachKharcha['date']}, "
                f"Category: {eachKharcha['category']}, "
                f"Description: {eachKharcha['description']}"
            )
            count += 1

        expense_number = int(input("Enter expense number you want to update: "))

        if expense_number >= 1 and expense_number <= len(expensesList):

            index = expense_number - 1

            new_amount = float(input("Enter new amount: "))
            new_date = input("Enter new date: ")
            new_category = input("Enter new category: ")
            new_description = input("Enter new description: ")

            expensesList[index]["amount"] = new_amount
            expensesList[index]["date"] = new_date
            expensesList[index]["category"] = new_category
            expensesList[index]["description"] = new_description

            print("Expense updated successfully!")

        else:
            print("Invalid expense number.")