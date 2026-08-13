from datetime import datetime
from adding_expenses01 import adding_expenses




# Expense Tracker Project

expensesList = []  # list of expenses in form of dictionary

print("Welcome to Expense Tracker:-")

while True:
    print("==== MENU ====")
    print("1. Add Expense")
    print("2. Update Expense")
    print("3. Delete Expense")
    print("4. View All Expenses")
    print("5. View Total Khrcha")
    print("6. Exit")

    choice = int(input("Please Enter Your Choice: "))






    # ADD EXPENSE
    if choice == 1:
        print(adding_expenses(expensesList))
    






        # UPDATE EXPENSE
    elif choice == 2:
        print(update_expenses(expensesList))








    # DELETE EXPENSE
    elif choice == 3:

        if len(expensesList) == 0:
            print("No Expenses Available to Delete.")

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

            expense_number = int(input("Enter expense number you want to delete: "))

            if expense_number >= 1 and expense_number <= len(expensesList):

                index = expense_number - 1

                deleted_expense = expensesList.pop(index)

                print("Expense deleted successfully!")

            else:
                print("Invalid expense number.")




    # VIEW ALL EXPENSES
    elif choice == 4:

        if len(expensesList) == 0:
            print("No Expenses Added. Jao pehle khrcha karo.")

        else:
            print("===== Ye raha aapka sara expense =====")

            count = 1

            for eachKharcha in expensesList:

                print(
                    f"Kharcha Number {count} -> "
                    f"{eachKharcha['amount']}, "
                    f"{eachKharcha['date']}, "
                    f"{eachKharcha['category']}, "
                    f"{eachKharcha['description']}, "
                )

                count = count + 1


    # VIEW TOTAL SPENDING
    elif choice == 5:

        total = 0

        for eachKrcha in expensesList:
            total = total + eachKrcha["amount"]

        print("\nTOTAL KHRCHA =", total)


    # EXIT
    elif choice == 6:

        print("Dhanyawad aapne humara system use kiya")
        break


    else:
        print("INVALID CHOICE. TRY AGAIN")