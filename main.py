from ml_model import predict_expense
from ml_model import predict_expense, category_chart, monthly_chart
from database import (
    add_expense,
    view_expenses,
    search_expense,
    update_expense,
    delete_expense,
    monthly_report,
    category_analysis,
    set_budget,
    budget_comparison,
    client
)


while True:

    print("\n========== SPENDWISE ==========")
    print("1. Add Expense")
    print("2. View All Expenses")
    print("3. Search Expense")
    print("4. Update Expense")
    print("5. Delete Expense")
    print("6. Exit")
    print("7. Monthly Expense Report")
    print("8. Category-wise Analysis")
    print("9. Set Monthly Budget")
    print("10. Budget Comparison")
    print("11. Predict Next Month Expense")
    print("12. Category Expense Chart")
    print("13. Monthly Expense Chart")

    choice = input("\nEnter your choice: ")

    if choice == "1":

        title = input("Enter expense title: ")
        amount = float(input("Enter amount: "))
        category = input("Enter category: ")
        payment = input("Enter payment method: ")
        date = input("Enter date (YYYY-MM-DD): ")
        description = input("Enter description: ")

        add_expense(title, amount, category, payment, date, description)

    elif choice == "2":
        view_expenses()

    elif choice == "3":
        title = input("Enter title to search: ")
        search_expense(title)

    elif choice == "4":
        title = input("Enter title to update: ")
        new_amount = float(input("Enter new amount: "))
        update_expense(title, new_amount)

    elif choice == "5":
        title = input("Enter title to delete: ")
        delete_expense(title)

    elif choice == "7":
        year = int(input("Enter year (YYYY): "))
        month = int(input("Enter month (1-12): "))
        monthly_report(year, month)

    elif choice == "8":
        category_analysis()

    elif choice == "9":
        year = int(input("Enter year (YYYY): "))
        month = int(input("Enter month (1-12): "))
        amount = float(input("Enter monthly budget: "))
        set_budget(year, month, amount)

    elif choice == "10":
        year = int(input("Enter year (YYYY): "))
        month = int(input("Enter month (1-12): "))
        budget_comparison(year, month)

    elif choice == "11":
        predict_expense()

    elif choice == "12":
        category_chart()

    elif choice == "13":
        monthly_chart()

    elif choice == "6":
        print("Thank you for using SpendWise!")
        client.close()
        break

    else:
        print("Invalid choice! Please try again.")
