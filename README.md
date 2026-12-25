# 📊 Customer Churn Analysis

### Exploratory Data Analysis using Python, Pandas & Matplotlib

## 📌 Project Overview

Customer Churn Analysis is a data analytics project that explores customer behavior and identifies patterns associated with customer attrition.

The objective is to analyze customer information, understand churn patterns, identify potential factors associated with customer loss, and generate actionable business insights that can help improve customer retention.

## 🎯 Project Objectives

- Analyze customer churn distribution.
- Understand customer subscription patterns.
- Explore the relationship between customer tenure and churn.
- Compare monthly charges between retained and churned customers.
- Analyze customer support tickets and churn.
- Generate meaningful business insights and recommendations.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and programming |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization (if used) |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

## 📂 Project Structure

```text
customer-churn-analysis/
│
├── customer_churn_analysis.py
├── customer_churn_sample.csv
├── customer_churn_cleaned.csv
├── visualizations/
│   ├── churn_distribution.png
│   ├── subscription_analysis.png
│   ├── monthly_charges.png
│   └── support_tickets.png
│
├── customer_churn_analysis_report.pdf
├── README.md
└── .gitignore
```

*Adjust filenames above if your actual project files have different names.*

## 🔍 Project Workflow

### 1. Data Collection
Loaded the customer churn dataset using Pandas.

### 2. Data Cleaning
- Checked for missing values.
- Identified duplicate records.
- Validated total charges.
- Checked numerical columns for potential outliers using the IQR method.
- Prepared a cleaned dataset.

### 3. Exploratory Data Analysis (EDA)
Analyzed:
- Customer demographics.
- Subscription types.
- Monthly charges.
- Customer tenure.
- Support tickets.
- Churn distribution.

### 4. Data Visualization
Created charts to understand customer behavior and identify patterns.

### 5. Business Insights
Interpreted the analysis results and developed customer retention recommendations.

## 📈 Key Business Insights

The dataset contains 15 customer records.

| Metric | Finding |
|---|---:|
| Total Customers | 15 |
| Retained Customers | 8 |
| Churned Customers | 7 |
| Churn Rate | 46.67% |
| Average Tenure (Retained) | 29.13 months |
| Average Tenure (Churned) | 7 months |
| Average Support Tickets (Retained) | 1 |
| Average Support Tickets (Churned) | 4.29 |

### Important Observations

1. **Customer Churn:** 46.67% of customers in this sample have churned.
2. **Customer Tenure:** Churned customers had a lower average tenure than retained customers.
3. **Customer Support:** Churned customers had a higher average number of support tickets.
4. **Monthly Charges:** Average monthly charges were lower among churned customers in this sample.

These findings indicate patterns worth investigating further. They do not establish that any single factor causes churn.

## 💡 Business Recommendations

- Improve customer support response times.
- Identify customers with repeated support issues.
- Develop customer onboarding and engagement programs.
- Monitor customers during their early subscription period.
- Investigate customer satisfaction and reasons for cancellation.
- Design retention strategies based on customer behavior.


## 📊 Project Visualizations

### 1. Customer Churn Distribution
![Churn Distribution](visualizations/churn_distribution.png)

### 2. Subscription Type Analysis
![Subscription Analysis](visualizations/subscription_analysis.png)

### 3. Monthly Charges Analysis
![Monthly Charges](visualizations/monthly_charges.png)

### 4. Customer Support Ticket Analysis
![Support Tickets](visualizations/support_tickets.png)


See the `visualizations/` folder for the generated charts.

# Customer Churn Analysis

## Power BI Dashboard

![Customer Churn Analysis Dashboard](dashboard.png)

## Project Overview

This project analyzes customer churn patterns,
subscription plans, support tickets, and revenue at risk.

## Key Insights

- Total Customers: 15
- Churned Customers: 7
- Churn Rate: 46.67%
- Retention Rate: 53.33%
- Revenue at Risk: $409.93


## ⚙️ How to Run This Project

### Step 1: Clone the repository

```bash
git clone https://github.com/sameer07tech/customer-churn-analysis.git
```

### Step 2: Open the project folder

```bash
cd customer-churn-analysis
```

### Step 3: Install dependencies

```bash
pip install pandas numpy matplotlib
```

If your Python script uses Seaborn, also install:

```bash
pip install seaborn
```

### Step 4: Run the Python file

```bash
python customer_churn_analysis.py
```

## ⚠️ Dataset Limitations

This project uses a small sample dataset containing only 15 customer records. Therefore, the findings are intended for learning and exploratory analysis and should not be generalized to a larger customer population without additional data.

## 🚀 Future Improvements

- Analyze a larger real-world customer dataset.
- Build an interactive Power BI or Tableau dashboard.
- Apply machine learning models to predict customer churn.
- Develop a customer retention prediction system.
- Perform deeper statistical analysis.

## 👨‍💻 Author

**Sameer Basha**

B.Tech – Computer Science and Engineering (AI)

Interested in Data Analytics, Python, SQL, Data Visualization and Machine Learning.

## 🔗 Project Repository

[Customer Churn Analysis – GitHub](https://github.com/sameer07tech/customer-churn-analysis)

---

⭐ If you find this project useful, feel free to explore the repository!
## 📄 Project Report

[View Customer Churn Analysis Report](customer_churn_analysis_report.pdf)
