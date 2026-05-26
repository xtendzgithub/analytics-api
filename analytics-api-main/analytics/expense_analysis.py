
import pandas as pd

def monthly_summary(csv_path):
    df = pd.read_csv(csv_path)

    summary = df.groupby("category")["amount"].sum().reset_index()

    print("Expense Summary:")
    print(summary)

    return summary

if __name__ == "__main__":
    monthly_summary("expenses.csv")
