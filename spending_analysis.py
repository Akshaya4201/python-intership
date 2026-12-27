
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Load expenses data
input_file = "expenses.csv"

try:
    df = pd.read_csv(input_file)

    # Clean column names
    df.columns = df.columns.str.strip().str.lower()

    # Clean dates
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    # Clean amounts
    df["amount"] = (
        df["amount"].astype(str)
        .str.replace(",", "", regex=False)
        .str.replace("₹", "", regex=False)
        .str.strip()
    )
    df["amount"] = pd.to_numeric(df["amount"], errors="coerce")

    # Clean category names
    df["category"] = (
        df["category"].astype(str)
        .str.strip()
        .str.title()
    )

    # Remove invalid rows
    df = df.dropna(subset=["date", "amount", "category"])
    df = df[df["amount"] >= 0]

    if df.empty:
        raise ValueError("No valid expense records found.")

    # Group spending by month
    df["month"] = df["date"].dt.to_period("M").astype(str)
    monthly_total = df.groupby("month")["amount"].sum()

    # Group spending by category
    category_total = df.groupby("category")["amount"].sum()

    # Save cleaned data
    df.to_csv("cleaned_expenses.csv", index=False)

    # Chart 1: Monthly spending
    monthly_total.plot(kind="bar", title="Monthly Spending")
    plt.xlabel("Month")
    plt.ylabel("Amount")
    plt.tight_layout()
    plt.savefig("monthly_spending.png")
    plt.close()

    # Chart 2: Category spending
    category_total.plot(
        kind="pie",
        autopct="%1.1f%%",
        title="Spending by Category"
    )
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("category_spending.png")
    plt.close()

    # Five findings
    print("\n===== SPENDING ANALYSIS =====")
    print("Total Spending:", round(df["amount"].sum(), 2))
    print("Highest Spending Month:", monthly_total.idxmax())
    print("Highest Spending Category:", category_total.idxmax())
    print("Average Expense:", round(df["amount"].mean(), 2))
    print("Number of Transactions:", len(df))

    print("\nAnalysis completed successfully!")

except FileNotFoundError:
    print("Error: expenses.csv file not found.")
except KeyError as error:
    print("Missing required column:", error)
except Exception as error:
    print("Error:", error)
