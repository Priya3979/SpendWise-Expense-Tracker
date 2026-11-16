# SpendWise – Intelligent Expense Tracking and Budget Prediction System

## Project Overview
SpendWise is a Python and MongoDB-based expense tracking application that helps users manage daily expenses, monitor monthly budgets, analyze spending patterns, and predict future expenses.

## Features
- Add, view, search, update, and delete expense records.
- Generate monthly expense reports using MongoDB aggregation.
- Analyze expenses category-wise.
- Set monthly budgets and compare spending against budgets.
- Predict future expenses using Linear Regression.
- Visualize category-wise and monthly expenses using Matplotlib.
- Validate expense data using MongoDB schema validation.

## Technologies Used
- Python
- MongoDB
- PyMongo
- Scikit-learn
- Matplotlib

## Project Structure
```text
SpendWise/
│
├── main.py
├── database.py
├── ml_model.py
├── requirements.txt
└── README.md
```

## Installation and Setup

1. Clone the repository:
```bash
git clone https://github.com/Priya3979/SpendWise-Expense-Tracker
```

2. Open the project folder:
```bash
cd SpendWise-Expense-Tracker
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Make sure MongoDB Server is installed and running locally.

5. Run the application:
```bash
python main.py
```

## Database Design
The project uses MongoDB with the database `SpendWiseDB` and two collections:
- `expenses` – stores expense details such as title, amount, category, payment method, date, and description.
- `budgets` – stores monthly budget information.

## Learning Outcomes
This project demonstrates MongoDB CRUD operations, document validation, aggregation pipelines, Python–MongoDB integration, basic machine learning, and data visualization.

## Author
P. Priya  
B.Tech – Computer Science and Engineering
