# Module 10 case study: Forecasting service demand with uncertainty

## Scenario

A fictional county service desk wants to plan weekly staffing. It has historical weekly request counts and several explanatory variables. The planning team does not want only a point forecast: underestimating demand may create long queues, while excessive staffing has a cost.

All data in this case study are synthetic and are designed for learning. They do not describe a real county, facility or population.

## Questions to answer

1. What is the target variable and what is the unit of analysis?
2. Is a count model or a continuous approximation appropriate for the chosen target?
3. How does the forecast change when the training window changes?
4. Are prediction intervals wide enough to include most held-out outcomes?
5. Are errors concentrated in high-demand weeks?
6. Would a probability forecast or interval change the staffing decision?

## Investigation plan

1. Define the forecast horizon and the information available at forecast time.
2. Plot the target over time and identify missing weeks, trend and possible seasonality.
3. Create a chronological training, calibration and test split. Do not shuffle future observations into the past.
4. Fit a simple baseline and a probabilistic or interval-producing model.
5. Evaluate point forecasts with MAE and RMSE, and intervals with empirical coverage and average width.
6. Compare subgroup performance for low-, medium- and high-demand weeks.
7. Describe limitations, including small samples, changing service rules and unusual events.

## Deliverables

- A reproducible notebook with a fixed random seed.
- A data dictionary and clear synthetic-data statement.
- A table of point metrics, interval coverage and interval width.
- A plot of actual outcomes and prediction intervals.
- A two-page decision memo that explains uncertainty and operational trade-offs.

## Discussion

An 80% interval that covers only 50% of held-out weeks is poorly calibrated for the intended use. An interval that covers 100% but is extremely wide may be unhelpful. Coverage and width must be considered together. If demand changes after a new policy or service channel is introduced, old calibration data may no longer represent the future.
