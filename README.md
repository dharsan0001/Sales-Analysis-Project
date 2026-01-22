# Sales-Analysis-Project
📊 Sales Analysis Project

SQL | Excel | Python | Power BI

📌 Project Overview

This project analyzes sales data to identify business trends, performance metrics, and actionable insights.
It demonstrates a complete end-to-end Data Analyst workflow, from raw data processing to interactive dashboard creation.

This project is built as part of my Data Analyst portfolio.

🎯 Project Objectives

Analyze total sales and profit performance

Identify top-performing regions and product categories

Track sales trends over time

Create KPIs for business decision-making

Build an interactive Power BI dashboard

🛠 Tools & Technologies Used

SQL Server – Data storage, querying, aggregation

Microsoft Excel – Data cleaning and preparation

Python (Pandas) – Data validation and analysis

Power BI – Data visualization and dashboard design

GitHub – Project version control and sharing

📂 Project Folder Structure
Sales-Analysis-Project/
│
├── PowerBI/
│   └── Sales_Analysis_PowerBI.pbix
│
├── Dataset/
│   └── sales_cleaned.xlsx
│
├── SQL/
│   └── sales_analysis.sql
│
├── README.md

📊 Dataset Description

File: sales_cleaned.xlsx
The dataset contains 500+ sales records.

Column Name	Description
OrderID	Unique order identifier
OrderDate	Date of order
CustomerName	Customer name
Category	Product category
SubCategory	Product sub-category
Region	Sales region
Segment	Customer segment
Total sales	Sales amount
Total profit	Profit amount
🧮 SQL Analysis

SQL Server was used to:

Import and validate data

Perform aggregations on sales and profit

Prepare data for visualization

Sample SQL Query
SELECT 
    Region,
    SUM([Total sales]) AS Total_Sales,
    SUM([Total profit]) AS Total_Profit,
    COUNT(OrderID) AS Total_Orders
FROM sales_data
GROUP BY Region;

📈 Power BI Dashboard
🔑 KPIs Created

Total Sales

Total Profit

Total Orders

Profit Margin (%)

📊 Visualizations

Sales by Category (Column Chart)

Sales by Region (Column Chart)

Sales Trend by Year (Line Chart)

Orders by Region (Bar Chart)

🎛 Interactive Features
Slicers

Year slicer (OrderDate)

Region slicer

All visuals dynamically update when slicers are applied.

🧠 DAX Measures Used
Total Sales = SUM(Sheet1[Total sales])

Total Profit = SUM(Sheet1[Total profit])

Total Orders = COUNT(Sheet1[OrderID])

Profit Margin % =
DIVIDE([Total Profit], [Total Sales], 0) * 100

📌 Key Insights

Certain regions generate high sales but lower profit margins

Technology and Office Supplies are major revenue contributors

Sales trends vary year-by-year

Profit Margin KPI provides better insight than sales alone

✅ Project Completion Checklist

✔ Data loaded correctly
✔ SQL queries executed successfully
✔ KPIs created using DAX
✔ Charts show meaningful insights
✔ Slicers working properly
✔ Dashboard formatted professionally
✔ Power BI file saved as .pbix

🚀 How to Use This Project

Clone or download the repository

Open Sales_Analysis_PowerBI.pbix in Power BI Desktop

Use slicers to explore data interactively

Review SQL and dataset files for reference

👤 Author

Dharsan Mathiyalagan
Aspiring Data Analyst
Skills: SQL | Excel | Python | Power BI

⭐ Conclusion

This project demonstrates my ability to perform end-to-end data analysis and present insights using industry-standard tools.

