# AI-Powered Sales Intelligence & Demand Forecasting Platform

An end-to-end Data Analytics and Machine Learning project built using the Superstore Sales Dataset. This project analyzes historical sales data, identifies business insights, and forecasts future sales to support data-driven business decisions.

## Project Overview

Businesses need to understand their sales performance, customer behavior, product profitability, and future demand.

This project combines SQL, Python, Machine Learning, and Power BI to transform raw sales data into meaningful business insights and support data-driven decision-making.

## Project Objectives

- Analyze historical sales and profit performance.
- Identify profitable and loss-making products.
- Understand regional and category-wise sales trends.
- Analyze customer segments and purchasing patterns.
- Build a Machine Learning model for sales forecasting.
- Develop an interactive Power BI dashboard.
- Generate actionable business insights and recommendations.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data analysis and forecasting |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Scikit-learn | Machine Learning |
| MySQL | SQL-based business analysis |
| Power BI | Interactive dashboard |
| Git & GitHub | Version control |

## Dataset

**Dataset:** Superstore Sales Dataset

The dataset contains 9,994 records and 21 columns.

Important fields include:

- Order ID and Order Date
- Customer and Product Information
- Category and Sub-Category
- Region and State
- Sales, Quantity, Discount, and Profit
- Shipping Information

## Project Workflow

1. Data Collection and Understanding
2. Data Cleaning and Preprocessing
3. SQL-Based Business Analysis
4. Exploratory Data Analysis (EDA)
5. Data Visualization
6. Machine Learning – Sales Forecasting
7. Power BI Dashboard Development
8. Business Insights and Recommendations

## Key Business Findings

| Metric | Result |
|---|---:|
| Total Records | 9,994 |
| Total Sales | $2,297,201.07 |
| Total Profit | $286,397.79 |
| Total Quantity Sold | 37,873 |
| Total Orders (Distinct Order IDs) | 5,009 |

### Category Analysis

- Technology recorded the highest sales at $836,154.10.
- Furniture generated comparatively low profit of $18,451.25.
- Office Supplies recorded the highest quantity sold.

### Regional Analysis

- West recorded the highest sales among the four regions.
- East was the second-highest sales region.
- South recorded the lowest sales.

### Product Analysis

- Canon imageCLASS 2200 Advanced Copier was among the most profitable products.
- Some products and sub-categories generated losses.
- Tables recorded a significant sub-category loss.

### Business Recommendations

- Review discount strategies to reduce potential profit losses.
- Focus on high-performing products and categories.
- Investigate loss-making products and sub-categories.
- Use regional sales trends to support business planning.
- Monitor customer purchasing patterns to improve retention.

## Machine Learning – Sales Forecasting

A Linear Regression model was developed using historical monthly sales data.

The model used the following input features:

- Month_Number
- Month

The dataset was split chronologically into training and testing periods. The first 40 months were used for training, while the remaining 8 months were used for testing.

A Seasonal Naive Baseline was used to compare the model's performance.

### Model Performance

| Model | MAE | RMSE |
|---|---:|---:|
| Seasonal Naive Baseline | 18,515.40 | 21,258.82 |
| Linear Regression | 10,713.92 | 16,873.32 |

The Linear Regression model achieved lower MAE and RMSE than the Seasonal Naive Baseline on the selected test period.

The model generated estimated monthly sales forecasts for January–June 2018.

These results are preliminary estimates from a simple Linear Regression model. Further validation and comparison with other forecasting methods are required before using the predictions for actual business decisions.

## Power BI Dashboard

The Power BI dashboard provides a visual overview of sales performance.

It includes:

- Total Sales KPI Card
- Total Profit KPI Card
- Total Orders KPI Card
- Sales by Category
- Sales by Region
- Sales by Segment
- Profit by Region
- Sales by Year
- Monthly Sales Trend
- Top 10 Products by Sales
- Interactive filters and slicers

## Project Structure

```text
cynaris-internship-mayur-patil/
│
├── sales-intelligence-capstone/
│   ├── data/
│   │   ├── Sample - Superstore.csv
│   │   └── cleaned_superstore.csv
│   │
│   ├── notebooks/
│   │   ├── 01_data_exploration.py
│   │   ├── 02_data_visualization.py
│   │   └── 03_forecast_visualization.py
│   │
│   ├── reports/
│   │   ├── graphs/
│   │   │   ├── category_sales.png
│   │   │   ├── category_profit.png
│   │   │   ├── region_profit.png
│   │   │   ├── monthly_sales_trend.png
│   │   │   └── sales_forecast.png
│   │   │
│   │   ├── business_insights.md
│   │   ├── model_evaluation.md
│   │   └── sales_forecast.csv
│   │
│   ├── src/
│   │   ├── import_data.py
│   │   ├── inspect_data.py
│   │   ├── sales_forecasting.py
│   │   └── test_connection.py
│   │
│   ├── Sales_Analysis_Queries.sql
│   └── Superstore_Sales_Dashboard.pbix
│
├── README.md
├── requirements.txt
├── setup_test.py
└── .gitignore
```

## How to Run the Project

### 1. Clone the Repository

```bash
git clone https://github.com/Mayurpatil2525/cynaris-internship-mayur-patil.git
```

### 2. Navigate to the Repository Folder

```bash
cd cynaris-internship-mayur-patil
```

### 3. Create a Virtual Environment

```bash
python -m venv venv
```

### 4. Activate the Virtual Environment

For Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Run Data Exploration

```bash
python sales-intelligence-capstone/notebooks/01_data_exploration.py
```

### 7. Run Data Visualization

```bash
python sales-intelligence-capstone/notebooks/02_data_visualization.py
```

### 8. Run Sales Forecasting

```bash
python sales-intelligence-capstone/src/sales_forecasting.py
```

### 9. Generate Forecast Visualization

```bash
python sales-intelligence-capstone/notebooks/03_forecast_visualization.py
```

**Note:** Run these commands from the main repository folder. MySQL analysis is performed separately using the SQL queries in `sales-intelligence-capstone/Sales_Analysis_Queries.sql`. A MySQL Server and the required database setup are needed to execute those queries.

## Future Improvements

- Compare multiple Machine Learning forecasting algorithms.
- Improve seasonal sales forecasting.
- Perform time-series cross-validation.
- Add more interactive business metrics.
- Improve dashboard design and reporting.
- Develop a more advanced sales analytics application.

## Conclusion

This project demonstrates an end-to-end data analytics workflow by combining SQL, Python, Machine Learning, and Business Intelligence.

It transforms raw sales data into useful business insights, analyzes product and regional performance, and generates preliminary future sales estimates.

## Author

**Mayur Patil**

**GitHub:** [Mayurpatil2525](https://github.com/Mayurpatil2525)

**Project:** Data Analyst Intern – Capstone Project

**Organization:** Cynaris Solutions Private Limited