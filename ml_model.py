
import pandas as pd
from pymongo import MongoClient
from sklearn.linear_model import LinearRegression
import matplotlib.pyplot as plt
from collections import defaultdict


def predict_expense():

    client = MongoClient("mongodb://127.0.0.1:27017/")
    db = client["SpendWiseDB"]
    expenses = db["expenses"]

    pipeline = [
        {
            "$group": {
                "_id": {
                    "year": {"$year": "$date"},
                    "month": {"$month": "$date"}
                },
                "total_expense": {"$sum": "$amount"}
            }
        },
        {
            "$sort": {
                "_id.year": 1,
                "_id.month": 1
            }
        }
    ]

    monthly_data = list(expenses.aggregate(pipeline))
    client.close()

    if len(monthly_data) < 2:
        print("Not enough monthly data for prediction!")
        print("Add expenses from at least 2 different months.")
        return

    df = pd.DataFrame(monthly_data)

    df["month_number"] = range(1, len(df) + 1)

    X = df[["month_number"]]
    y = df["total_expense"]

    model = LinearRegression()
    model.fit(X, y)

    next_month = [[len(df) + 1]]
    prediction = model.predict(next_month)

    print("\n----- EXPENSE PREDICTION -----")
    print("Predicted Next Month Expense: Rs.",
          round(max(0, prediction[0]), 2))

# CATEGORY-WISE EXPENSE CHART
def category_chart():

    client = MongoClient("mongodb://127.0.0.1:27017/")
    db = client["SpendWiseDB"]
    expenses = db["expenses"]

    pipeline = [
        {
            "$group": {
                "_id": "$category",
                "total": {"$sum": "$amount"}
            }
        }
    ]

    data = list(expenses.aggregate(pipeline))
    client.close()

    if not data:
        print("No expense data available!")
        return

    categories = [item["_id"] for item in data]
    amounts = [item["total"] for item in data]

    plt.pie(amounts, labels=categories, autopct="%1.1f%%")
    plt.title("Category-wise Expenses")
    plt.show()


# MONTHLY EXPENSE CHART
def monthly_chart():

    client = MongoClient("mongodb://127.0.0.1:27017/")
    db = client["SpendWiseDB"]
    expenses = db["expenses"]

    pipeline = [
        {
            "$group": {
                "_id": {
                    "year": {"$year": "$date"},
                    "month": {"$month": "$date"}
                },
                "total": {"$sum": "$amount"}
            }
        },
        {
            "$sort": {
                "_id.year": 1,
                "_id.month": 1
            }
        }
    ]

    data = list(expenses.aggregate(pipeline))
    client.close()

    if not data:
        print("No expense data available!")
        return

    months = [
        str(item["_id"]["month"]) + "/" + str(item["_id"]["year"])
        for item in data
    ]

    amounts = [item["total"] for item in data]

    plt.bar(months, amounts)
    plt.xlabel("Month")
    plt.ylabel("Total Expenses (Rs.)")
    plt.title("Monthly Expense Analysis")
    plt.show()
