import pandas as pd
import random
import datetime

# -------------------------------
# 1. Generate Sample Data
# -------------------------------
def generate_data():
    data = []
    names = ["Amit", "Riya", "John", "Sara", "Rahul", "Neha"]

    for i in range(1, 51):
        record = {
            "user_id": i,
            "name": random.choice(names),
            "age": random.randint(18, 60),
            "purchase_amount": random.randint(100, 5000),
            "date": datetime.date.today()
        }
        data.append(record)

    df = pd.DataFrame(data)
    return df

# -------------------------------
# 2. Data Cleaning
# -------------------------------
def clean_data(df):
    print("\nCleaning Data...")
    df.drop_duplicates(inplace=True)
    df["name"] = df["name"].str.upper()
    return df

# -------------------------------
# 3. Data Analysis
# -------------------------------
def analyze_data(df):
    print("\nAnalyzing Data...")

    avg_purchase = df["purchase_amount"].mean()
    max_purchase = df["purchase_amount"].max()
    min_purchase = df["purchase_amount"].min()

    print(f"Average Purchase: {avg_purchase}")
    print(f"Max Purchase: {max_purchase}")
    print(f"Min Purchase: {min_purchase}")

    return {
        "avg": avg_purchase,
        "max": max_purchase,
        "min": min_purchase
    }

# -------------------------------
# 4. Save Report
# -------------------------------
def save_report(df, stats):
    print("\nSaving Report...")

    df.to_csv("user_data.csv", index=False)

    with open("report.txt", "w") as f:
        f.write("==== DATA REPORT ====\n")
        f.write(f"Average Purchase: {stats['avg']}\n")
        f.write(f"Max Purchase: {stats['max']}\n")
        f.write(f"Min Purchase: {stats['min']}\n")

# -------------------------------
# 5. Main Function
# -------------------------------
def main():
    print("Starting Data Pipeline...\n")

    df = generate_data()
    df = clean_data(df)
    stats = analyze_data(df)
    save_report(df, stats)

    print("\nPipeline Completed Successfully!")

# -------------------------------
# Entry Point
# -------------------------------
if __name__ == "__main__":
    main()