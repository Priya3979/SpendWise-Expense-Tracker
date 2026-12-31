# 💰 SpendWise – Intelligent Expense Tracking and Budget Prediction System

SpendWise is a personal finance management application built using **Python, MongoDB, and Streamlit**. It helps users record expenses, manage budgets, analyze spending patterns, and predict future expenses using Machine Learning.

## 🚀 Features

### 📊 Expense Dashboard
- Interactive expense dashboard.
- Total spending and transaction summaries.
- Date-based expense filtering.
- Category-wise spending visualization.
- Download expense reports in CSV format.

### 💸 Expense Management
- Add new expenses.
- Search expenses by title.
- Filter expenses by category.
- Update and delete transactions.

### 📈 Expense Analytics
- Category-wise spending analysis.
- Monthly expense trends.
- Payment method analysis.
- Interactive charts using Plotly.

### 🎯 Budget Management
- Set monthly budgets.
- Track actual spending against budgets.
- Monitor budget utilization.
- Get alerts when budgets are exceeded.

### 🤖 Expense Prediction
- Predict next month's expenses using Linear Regression.
- Analyze historical monthly spending.
- Visualize spending trends.

### 💻 Command-Line Interface
- Original Python CLI application retained.
- Add, view, search, update and delete expenses.
- Generate expense reports and category analysis.

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend logic |
| MongoDB | Database |
| PyMongo | Database connectivity |
| Streamlit | Web application |
| Pandas | Data processing |
| Plotly | Interactive visualizations |
| Scikit-learn | Machine Learning |
| Matplotlib | Charts |

## 📁 Project Structure

```text
SpendWise/
│
├── app.py
├── main.py
├── database.py
├── ml_model.py
├── requirements.txt
├── README.md
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/Priya3979/SpendWise-Expense-Tracker.git
cd SpendWise-Expense-Tracker
```

### 2. Create a virtual environment

```bash
python -m venv venv
```

### 3. Activate the environment

Windows:

```bash
venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Start MongoDB

Make sure MongoDB is installed and its service is running.

### 6. Run the Streamlit dashboard

```bash
python -m streamlit run app.py
```

### 7. Run the original CLI application

```bash
python main.py
```

## 🗄️ Database

SpendWise uses MongoDB with the database name `SpendWiseDB`.

Collections:
- `expenses` – Stores expense transactions.
- `budgets` – Stores monthly budget records.

## 👩‍💻 Author

**Priya**

- GitHub: [Priya3979](https://github.com/Priya3979)
- Repository: [SpendWise – Expense Tracker](https://github.com/Priya3979/SpendWise-Expense-Tracker)

---

*SpendWise – Track your spending. Understand your habits. Plan smarter.*
