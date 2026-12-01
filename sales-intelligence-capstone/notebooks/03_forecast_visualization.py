
import pandas as pd
import matplotlib.pyplot as plt

# Load forecast results
forecast = pd.read_csv("sales-intelligence-capstone/reports/sales_forecast.csv")

# Create month labels
# Create month labels
forecast["Month"] = forecast["Forecast_Month"]

# Create forecast graph
plt.figure(figsize=(10, 5))

plt.plot(
    forecast["Month"],
    forecast["Predicted_Sales"],
    marker="o",
    linewidth=2,
    label="Predicted Sales"
)

plt.title("Next 6 Months Sales Forecast")
plt.xlabel("Forecast Months")
plt.ylabel("Predicted Sales ($)")
plt.grid(True)
plt.legend()

# Save graph
plt.savefig(
    "sales-intelligence-capstone/reports/graphs/sales_forecast.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()

print("Sales Forecast Graph Created Successfully!")
