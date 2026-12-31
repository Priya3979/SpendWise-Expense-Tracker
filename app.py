
import streamlit as st
import pandas as pd
from sklearn.linear_model import LinearRegression
import plotly.express as px
from database import client

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="SpendWise | Dashboard",
    page_icon="💰",
    layout="wide"
)

# ---------------- DATABASE ----------------
db = client["SpendWiseDB"]
expenses_collection = db["expenses"]


# ---------------- CUSTOM CSS ----------------
st.markdown("""
<style>
    .stApp {
        background-color: #f5f7fb;
    }

    [data-testid="stSidebar"] {
        background-color: #111827;
    }

    [data-testid="stSidebar"] * {
        color: #ffffff;
    }

    [data-testid="stMetric"] {
        background: white;
        padding: 22px;
        border-radius: 14px;
        border: 1px solid #e5e7eb;
        box-shadow: 0 2px 8px rgba(0,0,0,0.04);
    }

    [data-testid="stMetricLabel"] {
        color: #64748b;
        font-weight: 600;
    }

    [data-testid="stMetricValue"] {
        color: #111827;
        font-weight: 700;
    }

    h1 {
        color: #111827;
        font-weight: 750;
    }

    h2, h3 {
        color: #1f2937;
    }

    div.stButton > button {
        background-color: #2563eb;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 8px 20px;
        font-weight: 600;
    }

    div.stButton > button:hover {
        background-color: #1d4ed8;
        color: white;
    }

    [data-testid="stDataFrame"] {
        background-color: white;
        border-radius: 12px;
    }
</style>
""", unsafe_allow_html=True)


# ---------------- SIDEBAR ----------------
st.sidebar.title("💰 SpendWise")
st.sidebar.caption("Personal Finance Manager")
page = st.sidebar.radio(
    "Navigation",
    ["Dashboard", "Add Expense", "Manage Expenses", "Analytics", "Budget", "Expense Prediction"]
)

# ---------------- FETCH DATA ----------------
@st.cache_data(ttl=10)
def load_expenses():
    records = list(expenses_collection.find({}, {"_id": 0}))
    return pd.DataFrame(records)

df = load_expenses()

if not df.empty:
    df["date"] = pd.to_datetime(df["date"], errors="coerce")
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0)
    df = df.dropna(subset=["date"])


# ---------------- DASHBOARD ----------------
if page == "Dashboard":

    st.title("📊 Expense Dashboard")
    st.caption("Track your spending. Understand your habits. Plan smarter.")

    filtered_df = df.copy()

    if not df.empty:

        st.subheader("Filter Expenses")

        col1, col2 = st.columns(2)

        with col1:
            start_date = st.date_input(
                "Start Date",
                value=df["date"].min().date(),
                key="dashboard_start"
            )

        with col2:
            end_date = st.date_input(
                "End Date",
                value=df["date"].max().date(),
                key="dashboard_end"
            )

        if start_date > end_date:
            st.error("Start date cannot be after end date.")
            st.stop()

        filtered_df = df[
            (df["date"].dt.date >= start_date) &
            (df["date"].dt.date <= end_date)
        ]

    if filtered_df.empty:

        st.info("No expenses found for the selected date range.")

    else:

        total_expense = filtered_df["amount"].sum()
        total_transactions = len(filtered_df)
        average_expense = filtered_df["amount"].mean()

        monthly_total = filtered_df["amount"].sum()

        col1, col2, col3, col4 = st.columns(4)

        col1.metric("Total Expenses", f"₹{total_expense:,.2f}")
        col2.metric("Selected Period Spending", f"₹{monthly_total:,.2f}")
        col3.metric("Transactions", total_transactions)
        col4.metric("Average Expense", f"₹{average_expense:,.2f}")

        st.markdown("---")

        st.subheader("Category-wise Spending")

        category_data = (
            filtered_df.groupby("category")["amount"]
            .sum()
            .reset_index()
        )

        fig = px.pie(
            category_data,
            names="category",
            values="amount",
            hole=0.5,
            title="Expense Distribution"
        )

        st.plotly_chart(fig, use_container_width=True)

        st.subheader("Recent Transactions")

        recent_df = filtered_df.sort_values(
            "date", ascending=False
        ).head(10)

        st.dataframe(
            recent_df,
            use_container_width=True,
            hide_index=True
        )

    # CSV download - outside the if/else blocks
    st.markdown("---")
    st.subheader("Download Expense Report")

    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download CSV Report",
        data=csv_data,
        file_name="SpendWise_Expense_Report.csv",
        mime="text/csv",
        disabled=filtered_df.empty
    )


# ---------------- OTHER PAGES ----------------
elif page == "Add Expense":
    st.title("➕ Add New Expense")
    st.caption("Record your daily spending")

    with st.form("expense_form"):
        title = st.text_input("Expense Title", placeholder="e.g. Grocery shopping")

        col1, col2 = st.columns(2)

        with col1:
            amount = st.number_input(
                "Amount (₹)",
                min_value=0.01,
                step=10.0
            )

            category = st.selectbox(
                "Category",
                ["Food", "Travel", "Shopping", "Bills",
                 "Education", "Healthcare", "Entertainment", "Other"]
            )

        with col2:
            payment_method = st.selectbox(
                "Payment Method",
                ["Cash", "UPI", "Credit Card", "Debit Card", "Net Banking"]
            )

            expense_date = st.date_input("Expense Date")

        description = st.text_area("Description", placeholder="Optional notes")

        submitted = st.form_submit_button("Save Expense")

        if submitted:
            if not title.strip():
                st.error("Please enter an expense title.")
            elif amount <= 0:
                st.error("Amount must be greater than zero.")
            else:
                expenses_collection.insert_one({
                    "title": title.strip(),
                    "amount": float(amount),
                    "category": category,
                    "payment_method": payment_method,
                    "date": pd.Timestamp(expense_date).to_pydatetime(),
                    "description": description.strip()
                })

                st.success("Expense added successfully!")
                st.cache_data.clear()
                st.rerun()


elif page == "Manage Expenses":
    st.title("📝 Manage Expenses")
    st.caption("View, update and delete your transactions")

    # Fetch records from MongoDB
    records = list(expenses_collection.find().sort("date", -1))

    # Search box
    search_text = st.text_input("🔍 Search by expense title")

    # Category filter
    categories = ["All"] + sorted(
        set(record.get("category", "Other") for record in records)
    )

    selected_category = st.selectbox("Filter by Category", categories)

    # Apply filters
    if search_text:
        records = [
            record for record in records
            if search_text.lower() in record.get("title", "").lower()
        ]

    if selected_category != "All":
        records = [
            record for record in records
            if record.get("category") == selected_category
        ]

    # Display expenses
    if not records:
        st.info("No matching expenses found.")

    else:
        for record in records:
            with st.expander(
                f"{record.get('title', 'Untitled')} — ₹{record.get('amount', 0):,.2f}"
            ):
                st.write("Category:", record.get("category", "Other"))
                st.write("Payment:", record.get("payment_method", "N/A"))
                st.write("Date:", record.get("date", "N/A"))
                st.write("Description:", record.get("description", ""))

                new_amount = st.number_input(
                    "Update Amount (₹)",
                    min_value=0.01,
                    value=float(record.get("amount", 0.01)),
                    key=f"amount_{record['_id']}"
                )

                col1, col2 = st.columns(2)

                with col1:
                    if st.button("Update Amount", key=f"update_{record['_id']}"):
                        expenses_collection.update_one(
                            {"_id": record["_id"]},
                            {"$set": {"amount": float(new_amount)}}
                        )
                        st.cache_data.clear()
                        st.success("Expense updated!")
                        st.rerun()

                with col2:
                    if st.button("Delete Expense", key=f"delete_{record['_id']}"):
                        expenses_collection.delete_one(
                            {"_id": record["_id"]}
                        )
                        st.cache_data.clear()
                        st.success("Expense deleted!")
                        st.rerun()
                        
elif page == "Analytics":
    st.title("📈 Expense Analytics")
    st.caption("Understand your spending patterns")

    if df.empty:
        st.info("No expense data available for analytics.")
    else:
        # Category-wise spending
        st.subheader("Category-wise Spending")

        category_data = (
            df.groupby("category")["amount"]
            .sum()
            .reset_index()
            .sort_values("amount", ascending=False)
        )

        fig1 = px.bar(
            category_data,
            x="category",
            y="amount",
            color="category",
            title="Spending by Category",
            labels={"amount": "Amount (₹)", "category": "Category"}
        )
        st.plotly_chart(fig1, use_container_width=True)

        # Monthly spending trend
        st.subheader("Monthly Spending Trend")

        monthly_data = (
            df.assign(month=df["date"].dt.to_period("M").astype(str))
            .groupby("month")["amount"]
            .sum()
            .reset_index()
        )

        fig2 = px.line(
            monthly_data,
            x="month",
            y="amount",
            markers=True,
            title="Month-wise Expense Trend",
            labels={"amount": "Amount (₹)", "month": "Month"}
        )
        st.plotly_chart(fig2, use_container_width=True)

        # Payment method analysis
        st.subheader("Payment Method Analysis")

        payment_data = (
            df.groupby("payment_method")["amount"]
            .sum()
            .reset_index()
        )

        fig3 = px.pie(
            payment_data,
            names="payment_method",
            values="amount",
            hole=0.4,
            title="Spending by Payment Method"
        )
        st.plotly_chart(fig3, use_container_width=True)



elif page == "Budget":
    st.title("🎯 Budget Management")
    st.caption("Set monthly spending limits and track your expenses")

    budgets_collection = db["budgets"]

    col1, col2 = st.columns(2)

    with col1:
        budget_year = st.number_input(
            "Year",
            min_value=2020,
            max_value=2100,
            value=pd.Timestamp.today().year
        )

        budget_month = st.selectbox(
            "Month",
            list(range(1, 13)),
            index=pd.Timestamp.today().month - 1,
            format_func=lambda x: pd.Timestamp(2024, x, 1).strftime("%B")
        )

    with col2:
        budget_amount = st.number_input(
            "Monthly Budget (₹)",
            min_value=1.0,
            step=500.0
        )

    if st.button("Save Monthly Budget"):
        budgets_collection.update_one(
            {"year": int(budget_year), "month": int(budget_month)},
            {"$set": {"amount": float(budget_amount)}},
            upsert=True
        )
        st.success("Monthly budget saved!")
        st.rerun()

    st.markdown("---")
    st.subheader("Budget Overview")

    budget = budgets_collection.find_one({
        "year": int(budget_year),
        "month": int(budget_month)
    })

    selected_month_expenses = df[
        (df["date"].dt.year == int(budget_year)) &
        (df["date"].dt.month == int(budget_month))
    ] if not df.empty else pd.DataFrame()

    spent = (
        selected_month_expenses["amount"].sum()
        if not selected_month_expenses.empty else 0
    )

    if budget:
        limit = float(budget["amount"])
        remaining = limit - spent

        col1, col2, col3 = st.columns(3)

        col1.metric("Monthly Budget", f"₹{limit:,.2f}")
        col2.metric("Amount Spent", f"₹{spent:,.2f}")
        col3.metric("Remaining", f"₹{remaining:,.2f}")

        progress = min(spent / limit, 1.0)
        st.progress(progress)

        if spent > limit:
            st.error(f"Budget exceeded by ₹{abs(remaining):,.2f}!")
        else:
            st.success(f"You have ₹{remaining:,.2f} remaining.")
    else:
        st.info("No budget set for this month.")


elif page == "Expense Prediction":
    st.title("🤖 Expense Prediction")
    st.caption("Predict your next month's expenses using Machine Learning")

    if df.empty:
        st.info("Add some expenses before generating a prediction.")

    else:
        # Calculate total expenses for each month
        monthly_data = (
            df.groupby(df["date"].dt.to_period("M"))["amount"]
            .sum()
            .sort_index()
        )

        if len(monthly_data) < 2:
            st.warning("At least two months of expense data are required.")
        else:
            # Include months with no expenses as zero
            all_months = pd.period_range(
                start=monthly_data.index.min(),
                end=monthly_data.index.max(),
                freq="M"
            )

            monthly_data = monthly_data.reindex(
                all_months, fill_value=0
            )

            # Prepare training data
            X = [[i] for i in range(1, len(monthly_data) + 1)]
            y = monthly_data.values

            # Train Linear Regression model
            model = LinearRegression()
            model.fit(X, y)

            # Predict next month
            next_month_value = model.predict(
                [[len(monthly_data) + 1]]
            )[0]

            prediction = max(float(next_month_value), 0)

            next_month = monthly_data.index[-1] + 1

            st.markdown("---")
            st.subheader("Prediction Result")

            col1, col2 = st.columns(2)

            col1.metric(
                "Predicted Expense",
                f"₹{prediction:,.2f}"
            )

            col2.metric(
                "Prediction Month",
                next_month.strftime("%B %Y")
            )

            # Historical spending chart
            st.subheader("Historical Monthly Spending")

            chart_data = monthly_data.reset_index()
            chart_data.columns = ["Month", "Expense"]
            chart_data["Month"] = chart_data["Month"].astype(str)

            fig = px.bar(
                chart_data,
                x="Month",
                y="Expense",
                title="Monthly Expense History"
            )

            st.plotly_chart(fig, use_container_width=True)

            st.info(
                "Prediction is based on historical monthly spending "
                "using Linear Regression. It is an estimate, not a guarantee."
            )
