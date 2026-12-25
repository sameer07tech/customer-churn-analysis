import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import os

# Create visualization folder automatically
os.makedirs("visualizations", exist_ok=True)



# Load dataset
df = pd.read_csv("customer_churn_sample.csv")

# Display first five records
print(df.head())

# Display dataset shape
print("Dataset Shape:", df.shape)

# Display column information
print("\nColumn Information:")
print(df.info())

# Display statistical summary
print("\nStatistical Summary:")
print(df.describe())
missing_values = df.isnull().sum()

print("Missing Values:")
print(missing_values)
duplicates = df.duplicated().sum()

print("Duplicate Records:", duplicates)
# Check whether total charges match
# monthly charges multiplied by tenure

df["ExpectedCharges"] = (
    df["MonthlyCharges"] * df["TenureMonths"]
)

df["ChargeMismatch"] = (
    ~np.isclose(
        df["TotalCharges"],
        df["ExpectedCharges"]
    )
)

print(df[[
    "CustomerID",
    "TotalCharges",
    "ExpectedCharges",
    "ChargeMismatch"
]])
numeric_columns = [
    "Age",
    "TenureMonths",
    "MonthlyCharges",
    "TotalCharges",
    "SupportTickets"
]

for col in numeric_columns:

    Q1 = df[col].quantile(0.25)
    Q3 = df[col].quantile(0.75)

    IQR = Q3 - Q1

    lower_limit = Q1 - 1.5 * IQR
    upper_limit = Q3 + 1.5 * IQR

    outliers = df[
        (df[col] < lower_limit) |
        (df[col] > upper_limit)
    ]

    print(f"\nOutliers in {col}:")
    print(outliers[[col]])
    import matplotlib.pyplot as plt

churn_counts = df["Churn"].value_counts()

plt.figure(figsize=(7, 5))

plt.bar(
    churn_counts.index,
    churn_counts.values
)

plt.title("Customer Churn Distribution")
plt.xlabel("Churn Status")
plt.ylabel("Number of Customers")
plt.savefig("visualizations/churn_distribution.png",
            dpi=300, bbox_inches="tight")
plt.show()
subscription_counts = df["SubscriptionType"].value_counts()

plt.figure(figsize=(7, 5))

plt.bar(
    subscription_counts.index,
    subscription_counts.values
)

plt.title("Customers by Subscription Type")
plt.xlabel("Subscription Type")
plt.ylabel("Number of Customers")

plt.savefig("visualizations/subscription_distribution.png",
            dpi=300, bbox_inches="tight")
plt.show()
plt.figure(figsize=(7, 5))

plt.hist(df["MonthlyCharges"], bins=5)

plt.title("Monthly Charges Distribution")
plt.xlabel("Monthly Charges")
plt.ylabel("Frequency")
plt.savefig("visualizations/monthly_charges.png",
            dpi=300, bbox_inches="tight")

plt.show()
df.groupby("Churn")["SupportTickets"].mean().plot(
    kind="bar",
    figsize=(7, 5)
)

plt.title("Average Support Tickets by Churn Status")
plt.xlabel("Churn")
plt.ylabel("Average Support Tickets")
plt.savefig("visualizations/support_tickets.png",
            dpi=300, bbox_inches="tight")
plt.show()
print("\n========== CUSTOMER CHURN INSIGHTS ==========")

# Overall churn rate
churn_rate = (df["Churn"].value_counts(normalize=True) * 100)

print("\nChurn Percentage:")
print(churn_rate)

# Average monthly charges by churn
print("\nAverage Monthly Charges:")
print(df.groupby("Churn")["MonthlyCharges"].mean())

# Average tenure by churn
print("\nAverage Tenure:")
print(df.groupby("Churn")["TenureMonths"].mean())

# Average support tickets by churn
print("\nAverage Support Tickets:")
print(df.groupby("Churn")["SupportTickets"].mean())

# Churn by subscription
print("\nChurn by Subscription Type:")
print(pd.crosstab(df["SubscriptionType"], df["Churn"]))
# Create a copy of the dataset
cleaned_df = df.copy()

# Remove duplicate records
cleaned_df = cleaned_df.drop_duplicates()

# Save cleaned dataset
cleaned_df.to_csv(
    "customer_churn_cleaned.csv",
    index=False
)

print("Cleaned dataset saved successfully!")
print("\nAverage Support Tickets by Churn:")
print(df.groupby("Churn")["SupportTickets"].mean())