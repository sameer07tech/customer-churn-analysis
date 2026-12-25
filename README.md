# 📊 Customer Churn Analysis

### Exploratory Data Analysis using Python, Pandas, Matplotlib & Power BI

[![Python](https://img.shields.io/badge/Python-3.x-blue?logo=python)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20Analysis-150458?logo=pandas)](https://pandas.pydata.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-Dashboard-F2C811?logo=powerbi)](https://powerbi.microsoft.com/)
[![GitHub](https://img.shields.io/badge/GitHub-Repository-black?logo=github)](https://github.com/)

---

## 📌 1. Project Overview

Customer Churn Analysis is a data analytics project focused on understanding customer behavior and identifying patterns associated with customer attrition.

The project analyzes customer information, subscription patterns, monthly charges, customer tenure, and support ticket activity to identify potential factors associated with customer churn.

Using Python for Exploratory Data Analysis (EDA) and Power BI for interactive visualization, this project generates meaningful business insights that can help organizations improve customer retention and reduce revenue loss.

## 🎯 2. Project Objectives

- Analyze customer churn distribution.
- Understand customer subscription patterns.
- Explore the relationship between customer tenure and churn.
- Compare monthly charges between retained and churned customers.
- Analyze customer support tickets and churn.
- Identify subscription plans with higher customer churn.
- Calculate monthly revenue at risk.
- Generate meaningful business insights and recommendations.

## 🛠️ 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and programming |
| Pandas | Data manipulation and cleaning |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Seaborn | Statistical visualization (if used) |
| Power BI | Interactive dashboard development |
| VS Code | Development environment |
| Git & GitHub | Version control and project hosting |

## 📂 4. Project Structure

```text
customer-churn-analysis/
│
├── customer_churn_analysis.py
├── customer_churn_sample.csv
├── customer_churn_cleaned.csv
│
├── visualizations/
│   ├── churn_distribution.png
│   ├── subscription_analysis.png
│   ├── monthly_charges.png
│   └── support_tickets.png
│
├── dashboard.png
├── Customer_Churn_Analysis.pbix
├── customer_churn_analysis_report.pdf
├── requirements.txt
├── README.md
└── .gitignore
```

*Note: Adjust filenames to match your actual repository files.*

## 🔍 5. Project Workflow

### 5.1 Data Collection
- Loaded the customer churn dataset using Pandas.
- Explored the dataset structure and available features.

### 5.2 Data Cleaning
- Checked for missing values.
- Identified duplicate records.
- Validated total charges.
- Checked numerical columns for potential outliers using the IQR method.
- Prepared and exported the cleaned dataset.

### 5.3 Exploratory Data Analysis (EDA)

Analyzed the following customer attributes:

- Customer demographics.
- Subscription types.
- Monthly charges.
- Customer tenure.
- Support tickets.
- Churn distribution.

### 5.4 Data Visualization
- Created charts using Matplotlib and other visualization libraries where applicable.
- Compared churn patterns across customer segments.
- Visualized important business metrics.

### 5.5 Power BI Dashboard
- Developed five KPI cards.
- Created four interactive data visualizations.
- Added subscription plan and churn status slicers.
- Analyzed revenue at risk and customer retention.

### 5.6 Business Insights
- Interpreted analytical results.
- Identified customer segments associated with higher churn.
- Developed customer retention recommendations.

## 📈 6. Key Business Insights

The dataset contains 15 customer records.

### Customer Churn Analysis

| Metric | Finding |
|---|---:|
| Total Customers | 15 |
| Retained Customers | 8 |
| Churned Customers | 7 |
| Churn Rate | 46.67% |
| Retention Rate | 53.33% |
| Average Tenure (Retained) | 29.13 months |
| Average Tenure (Churned) | 7 months |
| Average Support Tickets (Retained) | 1.00 |
| Average Support Tickets (Churned) | 4.29 |
| Revenue at Risk | $409.93 |

### Important Observations

1. **Customer Churn:** 46.67% of customers in this sample have churned.

2. **Customer Tenure:** Churned customers had a lower average tenure than retained customers.

3. **Customer Support:** Churned customers had a higher average number of support tickets.

4. **Monthly Charges:** Average monthly charges were lower among churned customers in this sample.

5. **Subscription Analysis:** The Basic subscription plan recorded the highest number of churned customers and the highest revenue at risk.

These findings indicate patterns worth investigating further. They do not establish that any single factor causes customer churn.

## 📊 7. Python Project Visualizations

### 7.1 Customer Churn Distribution

![Churn Distribution](visualizations/churn_distribution.png)

### 7.2 Subscription Type Analysis

![Subscription Analysis](visualizations/subscription_analysis.png)

### 7.3 Monthly Charges Analysis

![Monthly Charges](visualizations/monthly_charges.png)

### 7.4 Customer Support Ticket Analysis

![Support Tickets](visualizations/support_tickets.png)

## 📊 8. Power BI Dashboard

The Power BI dashboard provides an interactive overview of customer churn, subscription plans, support tickets, customer retention, and revenue at risk.

### Dashboard Preview

![Customer Churn Analysis Dashboard](dashboard.png)

### Key Performance Indicators (KPIs)

| KPI | Value |
|---|---:|
| Total Customers | 15 |
| Churned Customers | 7 |
| Churn Rate | 46.67% |
| Retention Rate | 53.33% |
| Revenue at Risk | $409.93 |

### Dashboard Visualizations

1. Customer Churn Distribution.
2. Customer Churn by Subscription Plan.
3. Average Support Tickets by Churn Status.
4. Monthly Revenue at Risk by Subscription Plan.

### Interactive Filters

- Subscription Plan.
- Customer Churn Status.

## 💡 9. Business Recommendations

Based on the analysis, the following strategies could help improve customer retention:

- Improve customer support response and resolution times.
- Identify customers with repeated support issues.
- Develop customer onboarding and engagement programs.
- Monitor customers during their early subscription period.
- Investigate customer satisfaction and reasons for cancellation.
- Design targeted retention strategies for high-risk subscription segments.

## ⚙️ 10. How to Run This Project

### Step 1: Clone the Repository

```bash
git clone https://github.com/sameer07tech/customer-churn-analysis.git
```

### Step 2: Navigate to the Project Folder

```bash
cd customer-churn-analysis
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

Alternatively:

```bash
pip install pandas numpy matplotlib
```

If your Python script uses Seaborn:

```bash
pip install seaborn
```

### Step 4: Run the Python Analysis

```bash
python customer_churn_analysis.py
```

### Step 5: Open the Power BI Dashboard

Open `Customer_Churn_Analysis.pbix` using Power BI Desktop.

## ⚠️ 11. Dataset Limitations

This project uses a small sample dataset containing only 15 customer records.

Therefore:

- Findings are intended for learning and exploratory analysis.
- Results may not represent actual customer populations.
- Statistical conclusions should be treated cautiously.
- Further analysis using a larger real-world dataset is recommended.

## 🚀 12. Future Improvements

- Analyze a larger real-world customer dataset.
- Improve dashboard interactivity and visualizations.
- Apply machine learning models to predict customer churn.
- Develop a customer retention prediction system.
- Perform deeper statistical analysis.
- Build an automated customer churn reporting system.

## 📚 13. Skills Demonstrated

- Data Cleaning and Preprocessing.
- Exploratory Data Analysis (EDA).
- Python Data Analysis.
- Pandas and NumPy.
- Data Visualization.
- Power BI Dashboard Development.
- Business KPI Analysis.
- Business Insight Generation.
- Git and GitHub.

## 👨‍💻 14. Author

**Sameer Basha**

B.Tech – Computer Science and Engineering (AI)

Aspiring Data Analyst

**Technical Interests:** Python | SQL | Power BI | Data Analytics | Business Intelligence | Machine Learning

## 🔗 15. Project Repository

[Customer Churn Analysis – GitHub Repository](https://github.com/sameer07tech/customer-churn-analysis)

## 📄 16. Project Report

[View Customer Churn Analysis Report](customer_churn_analysis_report.pdf)

---

⭐ If you find this project useful, feel free to explore the repository and give it a star!

**Thank you for visiting!**
