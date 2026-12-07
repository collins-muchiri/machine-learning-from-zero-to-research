# Case study: Forecasting essential supply demand

## Scenario

A fictional regional response organisation distributes hygiene kits to 12 service points. Planners estimate next month's requirement from last month's distribution totals and local staff judgement. Stock-outs occur at some locations while other locations receive excess stock.

The organisation is considering a forecasting tool to help prepare a draft allocation. It is advisory: an authorised logistics officer remains accountable for final orders and may override the forecast with a documented reason. **All entities and numbers in this case are synthetic and for education only.**

## 1. Define the decision

**Decision:** How many kits should each service point request for the next four weeks?

**Potential ML task:** Predict weekly kit demand by service point using information available before the forecast period.

**Unit of analysis:** One service point per week.

**Candidate features:** Recent demand history, active service days, planned outreach events, stock availability and calendar effects. Population-related or sensitive variables require a specific justification and governance.

**Target:** Number of kits issued or requested during the forecast week. The team must decide which quantity best represents need. Historical distributions may be constrained by stock and therefore understate unmet need.

**Intended users:** Logistics planners and authorised service-point staff.

## 2. Identify data limitations

Questions for the data steward:

1. Are all service points represented for the same period?
2. Does a missing week mean zero demand or missing reporting?
3. Did stock-outs censor recorded distributions?
4. Are planned outreach events known before the forecast date?
5. Are identifiers consistent, and are records duplicated?
6. Are collection and retention practices proportionate to the task?

A key distinction: an observed distribution is not necessarily the same as underlying need. If stock is unavailable, the recorded amount can reflect supply constraints rather than demand.

## 3. Establish baselines

- **Last-period baseline:** predict next week's demand using the most recent observed week.
- **Rolling baseline:** predict using the average of the previous four comparable weeks.

A learned model should not be called useful until it improves on an appropriate baseline on a time-ordered holdout and does not create unacceptable error patterns or operational costs.

## 4. Evaluation design

Use earlier weeks for training and later weeks for validation and test. Do not randomly mix future observations into training. Evaluate MAE in kits because planners can interpret its units. Also report error by service point and periods affected by supply interruption. Investigate large under-forecasts separately from over-forecasts because their consequences differ.

## 5. Human and operational safeguards

- Show the recent history and data-quality warnings behind each forecast.
- Present an uncertainty indication where feasible, not just a point estimate.
- Require human approval before generating stock orders.
- Record overrides and reasons without treating every override as proof of model failure.
- Define a fallback procedure for missing data or unavailable service.
- Monitor stock-outs, excess stock, forecast error and changes in service activity.
- Give service points a route to correct inaccurate records or challenge unsuitable recommendations.

## Group discussion

1. Is historical distribution a valid proxy for need? What additional evidence would help?
2. What is the cost of under-forecasting compared with over-forecasting?
3. Which features are known at forecast time?
4. How might a model perform worse at low-volume service points?
5. What evidence would justify discontinuing the model?

**Group output:** a two-page analysis containing decision statement, unit of analysis, target, candidate features, two baselines, split strategy, metrics, risks and human controls.

**Facilitator note:** The learning objective is not to solve a logistics problem with a sophisticated algorithm. It is to expose the assumptions that must be settled before algorithm selection.
