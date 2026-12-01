
import pandas as pd
import numpy as np
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error

# 1. Load dataset
df = pd.read_csv("sales-intelligence-capstone/data/cleaned_superstore.csv")
df["Order Date"] = pd.to_datetime(df["Order Date"])

# 2. Calculate monthly sales
monthly_sales = (
    df.groupby(df["Order Date"].dt.to_period("M"))["Sales"]
    .sum()
    .reset_index()
)

# 3. Create time features
monthly_sales["Month_Number"] = range(1, len(monthly_sales) + 1)

monthly_sales["Month"] = (
    monthly_sales["Order Date"].dt.month
)

monthly_sales["Year"] = (
    monthly_sales["Order Date"].dt.year
)

# 4. Prepare features and target
X = monthly_sales[["Month_Number", "Month"]]
y = monthly_sales["Sales"]

# 5. Split training and testing data
X_train = X.iloc[:40]
X_test = X.iloc[40:]

y_train = y.iloc[:40]
y_test = y.iloc[40:]

# Seasonal Naive Baseline
baseline_predictions = y.iloc[28:36].reset_index(drop=True)

baseline_mae = mean_absolute_error(
    y_test,
    baseline_predictions
)

baseline_rmse = np.sqrt(
    mean_squared_error(y_test, baseline_predictions)
)

print("\nSeasonal Baseline Performance:")
print("Baseline MAE:", round(baseline_mae, 2))
print("Baseline RMSE:", round(baseline_rmse, 2))

# 6. Train model
model = LinearRegression()
model.fit(X_train, y_train)

# 7. Predict test data
predictions = model.predict(X_test)

# 8. Evaluate model
mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(mean_squared_error(y_test, predictions))

print("\nImproved Model Training Completed!")

print("\nModel Performance:")
print("MAE:", round(mae, 2))
print("RMSE:", round(rmse, 2))

# # 9. Predict next 6 months
last_month = monthly_sales["Order Date"].max()

last_month = last_month.to_timestamp()

future_dates = pd.date_range(
    start=last_month + pd.offsets.MonthBegin(1),
    periods=6,
    freq="MS"
)

future_months = pd.DataFrame({
    "Month_Number": range(
        len(monthly_sales) + 1,
        len(monthly_sales) + 7
    ),
    "Month": future_dates.month,
    "Year": future_dates.year,
    "Forecast_Month": future_dates.strftime("%B %Y")
})
future_predictions = model.predict(
    future_months[["Month_Number", "Month"]]
)
# Save forecast results
forecast_results = future_months.copy()

forecast_results["Predicted_Sales"] = np.round(
    future_predictions, 2
)

forecast_results.to_csv(
    "sales-intelligence-capstone/reports/sales_forecast.csv",
    index=False
)

print("\nForecast Results Saved Successfully!")

print("\nNext 6 Months Sales Forecast:")

for i, prediction in enumerate(future_predictions, 1):
    print(f"Month {i}: ${prediction:.2f}")

print("\nSales Forecasting Completed Successfully!")
