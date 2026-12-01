# Model Evaluation Report

## 1. Project Title
AI-Powered Sales Intelligence & Demand Forecasting Platform

## 2. Model Used
Linear Regression

## 3. Objective
The objective of this model is to predict sales for the next six months using historical monthly sales data from the Superstore dataset.

## 4. Model Evaluation Methodology
The dataset contains monthly sales records from January 2014 to December 2017.

The data was divided chronologically:
- Training data: First 40 months
- Testing data: Remaining 8 months

A Seasonal Naive Baseline was also implemented for comparison. It uses sales from the same months in the previous year as predictions.

## 5. Model Evaluation Metrics

| Evaluation Metric | Seasonal Baseline | Linear Regression |
|---|---:|---:|
| Mean Absolute Error (MAE) | 18,515.40 | 10,713.92 |
| Root Mean Squared Error (RMSE) | 21,258.82 | 16,873.32 |

Lower MAE and RMSE values indicate better prediction performance.

The Linear Regression model achieved lower errors than the Seasonal Naive Baseline on the selected test period.

## 6. Next 6 Months Sales Forecast

| Forecast Month | Predicted Sales |
|---|---:|
| January 2018 | $35,991.94 |
| February 2018 | $40,778.27 |
| March 2018 | $45,564.59 |
| April 2018 | $50,350.92 |
| May 2018 | $55,137.24 |
| June 2018 | $59,923.57 |

## 7. Model Performance Analysis

The Linear Regression model was trained using historical monthly sales data with Month_Number and Month as input features.

The model achieved an MAE of 10,713.92 and an RMSE of 16,873.32 on the selected test period.

Compared with the Seasonal Naive Baseline, Linear Regression produced lower MAE and RMSE values. This indicates better performance on this particular test period.

The forecast shows an increasing sales trend over the next six months. These predictions are estimates and should not be considered guaranteed future sales.

## 8. Limitations

- The model uses a simple Linear Regression approach.
- The evaluation uses a single chronological train-test split.
- The model does not capture all possible seasonal and business-related factors.
- Actual future sales may differ from the predicted values.

## 9. Future Improvements

- Experiment with additional seasonal features.
- Perform time-series cross-validation.
- Compare with other forecasting algorithms.
- Include additional business-related variables where available.
- Monitor prediction performance using new sales data.

## 10. Conclusion

The project demonstrates how machine learning can support sales forecasting and business decision-making.

Linear Regression performed better than the Seasonal Naive Baseline on the selected test period. Further validation and model improvements can help develop a more reliable sales forecasting solution.