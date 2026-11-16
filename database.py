
from pymongo import MongoClient
from datetime import datetime

# Connect to MongoDB
client = MongoClient("mongodb://127.0.0.1:27017/")

db = client["SpendWiseDB"]
expenses = db["expenses"]



# CREATE: Add a new expense
def add_expense(title, amount, category, payment_method, date, description):

    if amount <= 0:
        print("Amount must be greater than zero!")
        return

    if not title.strip():
        print("Title cannot be empty!")
        return

    try:
        expense_date = datetime.strptime(date, "%Y-%m-%d")
    except ValueError:
        print("Invalid date! Use YYYY-MM-DD.")
        return

    expense = {
        "title": title,
        "amount": float(amount),
        "category": category,
        "payment_method": payment_method,
        "date": expense_date,
        "description": description
    }

    result = expenses.insert_one(expense)

    print("Expense added successfully!")
    print("Expense ID:", result.inserted_id)



# READ: View all expenses
def view_expenses():

    all_expenses = expenses.find()

    print("\n----- ALL EXPENSES -----")

    for item in all_expenses:
        print("\nID:", item["_id"])
        print("Title:", item["title"])
        print("Amount: Rs.", item["amount"])
        print("Category:", item["category"])
        print("Payment:", item["payment_method"])
        print("Date:", item["date"].strftime("%Y-%m-%d"))
        print("Description:", item["description"])

# SEARCH: Find an expense by title
def search_expense(title):

    result = expenses.find(
        {"title": {"$regex": title, "$options": "i"}}
    )

    found = False

    for item in result:
        found = True
        print("\n----- EXPENSE FOUND -----")
        print("ID:", item["_id"])
        print("Title:", item["title"])
        print("Amount: Rs.", item["amount"])
        print("Category:", item["category"])
        print("Payment:", item["payment_method"])
        print("Date:", item["date"].strftime("%Y-%m-%d"))
        print("Description:", item["description"])

    if not found:
        print("No expense found!")


# UPDATE: Update an expense
def update_expense(title, new_amount):

    result = expenses.update_one(
        {"title": title},
        {"$set": {"amount": float(new_amount)}}
    )

    if result.matched_count > 0:
        print("Expense updated successfully!")
    else:
        print("Expense not found!")


# DELETE: Delete an expense
def delete_expense(title):

    result = expenses.delete_one({"title": title})

    if result.deleted_count > 0:
        print("Expense deleted successfully!")
    else:
        print("Expense not found!")


# MONTHLY REPORT: Calculate total monthly expenses
def monthly_report(year, month):

    start_date = datetime(year, month, 1)

    if month == 12:
        end_date = datetime(year + 1, 1, 1)
    else:
        end_date = datetime(year, month + 1, 1)

    pipeline = [
        {
            "$match": {
                "date": {
                    "$gte": start_date,
                    "$lt": end_date
                }
            }
        },
        {
            "$group": {
                "_id": None,
                "total_expense": {"$sum": "$amount"},
                "number_of_expenses": {"$sum": 1}
            }
        }
    ]

    result = list(expenses.aggregate(pipeline))

    if result:
        print("\n----- MONTHLY EXPENSE REPORT -----")
        print("Month:", month, year)
        print("Total Expenses: Rs.", result[0]["total_expense"])
        print("Number of Transactions:", result[0]["number_of_expenses"])
    else:
        print("No expenses found for this month!")

# CATEGORY ANALYSIS
def category_analysis():

    pipeline = [
        {
            "$group": {
                "_id": "$category",
                "total_amount": {"$sum": "$amount"},
                "total_transactions": {"$sum": 1}
            }
        },
        {
            "$sort": {"total_amount": -1}
        }
    ]

    result = expenses.aggregate(pipeline)

    print("\n----- CATEGORY-WISE EXPENSE ANALYSIS -----")

    for item in result:
        print("\nCategory:", item["_id"])
        print("Total Amount: Rs.", item["total_amount"])
        print("Transactions:", item["total_transactions"])



# SET MONTHLY BUDGET
def set_budget(year, month, amount):

    # Validate budget
    if amount <= 0:
        print("Budget must be greater than zero!")
        return

    if month < 1 or month > 12:
        print("Invalid month!")
        return

    budget = {
        "year": year,
        "month": month,
        "amount": float(amount)
    }

    result = db["budgets"].update_one(
        {"year": year, "month": month},
        {"$set": budget},
        upsert=True
    )

    print("Monthly budget saved successfully!")



# BUDGET COMPARISON
def budget_comparison(year, month):

    budget = db["budgets"].find_one({
        "year": year,
        "month": month
    })

    if budget is None:
        print("No budget set for this month!")
        return

    start_date = datetime(year, month, 1)

    if month == 12:
        end_date = datetime(year + 1, 1, 1)
    else:
        end_date = datetime(year, month + 1, 1)

    pipeline = [
        {
            "$match": {
                "date": {
                    "$gte": start_date,
                    "$lt": end_date
                }
            }
        },
        {
            "$group": {
                "_id": None,
                "total": {"$sum": "$amount"}
            }
        }
    ]

    result = list(expenses.aggregate(pipeline))

    total_spent = result[0]["total"] if result else 0
    budget_amount = budget["amount"]

    print("\n----- BUDGET COMPARISON -----")
    print("Monthly Budget: Rs.", budget_amount)
    print("Total Spent: Rs.", total_spent)

    if total_spent <= budget_amount:
        print("Remaining Budget: Rs.", budget_amount - total_spent)
        print("Status: Within Budget!")
    else:
        print("Budget Exceeded By: Rs.", total_spent - budget_amount)
        print("Status: Budget Exceeded!")


