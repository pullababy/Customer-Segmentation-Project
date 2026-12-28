# Customer Segmentation Project

## Project Overview
This project focuses on segmenting mall customers based on their annual income and spending score using Machine Learning.

The K-Means Clustering algorithm is used to group customers into five different segments. Python is used for data analysis and clustering, and Power BI is used to create an interactive dashboard.

## Objectives
- Analyze customer demographics and purchasing behaviour.
- Identify customer groups based on income and spending.
- Apply K-Means clustering.
- Visualize customer segments using charts and a Power BI dashboard.

## Tools and Technologies
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Power BI
- VS Code

## Dataset
The Mall Customers dataset contains 200 customer records and five columns:
- CustomerID
- Gender
- Age
- Annual Income (k$)
- Spending Score (1-100)

## Project Workflow
1. Imported the customer dataset using Pandas.
2. Checked dataset information and missing values.
3. Performed exploratory data analysis.
4. Created data visualizations.
5. Applied feature scaling.
6. Used the K-Means clustering algorithm to create five customer groups.
7. Analyzed the customer segments.
8. Exported the clustering results into CSV files.
9. Created an interactive Power BI dashboard.

## Power BI Dashboard
The dashboard includes:
- Total Customers
- Average Customer Age
- Average Annual Income
- Average Spending Score
- Customer Distribution by Cluster
- Gender Distribution
- Customer Segmentation Scatter Plot
- Gender and Cluster Filters

## Key Findings
- Total customers: 200
- Average customer age: 38.85 years
- Average annual income: $60.56 thousand
- Average spending score: 50.20

## Project Structure
```text
Customer_Segmentation_Project/
│
├── dataset/
│   └── Mall_Customers.csv
│
├── python/
│   └── customer_segmentation.py
│
├── visualizations/
│
├── dashboard/
│   └── Customer_Segmentation_Dashboard.pbix
│
├── report/
│   ├── customer_segmentation_results.csv
│   └── cluster_analysis_summary.csv
│
└── README.md
```

## How to Run
1. Install the required Python libraries.
2. Open the project folder in VS Code.
3. Run:

```bash
python .\\python\\customer_segmentation.py
```

## Learning Outcomes
- Data cleaning and analysis using Pandas.
- Data visualization using Matplotlib and Seaborn.
- Customer segmentation using K-Means.
- Building interactive dashboards using Power BI.
- Understanding customer behaviour through data analysis.
