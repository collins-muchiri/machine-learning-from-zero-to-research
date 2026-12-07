# Module 06 exercises and solutions

Try each exercise before reading the solution. Use the module notebooks to verify calculations and inspect model behaviour.

## Exercise 1: Task formulation

A team wants to predict the number of service requests received next month.

**Question:** Is this regression or classification? What is the target?

**Solution:** It is a regression task if the target is a numerical count. The target is next month's request count, defined at a particular site or service unit and reporting period.

## Exercise 2: Feature and target

A table contains record_id, waiting_days, travel_distance_km and referral_completed.

**Question:** Which fields should be considered predictors for a simple model?

**Solution:** waiting_days and travel_distance_km may be predictors if they are known at prediction time and appropriate to use. referral_completed is the target. record_id should normally be excluded because it identifies a row rather than describing the case.

## Exercise 3: Least squares

A model predicts 15 when the observed target is 19.

**Question:** Calculate the residual and squared error.

**Solution:** Residual y-y_hat = 4. Squared error = 16.

## Exercise 4: Regularisation

**Question:** What is the conceptual difference between ridge and lasso?

**Solution:** Ridge uses an L2 coefficient penalty and shrinks coefficients towards zero. Lasso uses an L1 penalty and can set some coefficients exactly to zero. Both trade training fit against coefficient complexity.

## Exercise 5: Logistic regression

**Question:** What probability does the sigmoid function return when its input score is zero?

**Solution:** 0.5, because 1/(1+exp(0))=1/2.

## Exercise 6: KNN

**Question:** Why should KNN features often be standardised?

**Solution:** KNN uses distances. A feature with a large numeric range can dominate the distance and overwhelm smaller-scale features even when they are substantively important.

## Exercise 7: Naive Bayes

**Question:** State the naive assumption and one implication.

**Solution:** Features are assumed conditionally independent given the class. Correlated features can violate the assumption, although the classifier may still be useful as a baseline.

## Exercise 8: Tree complexity

**Question:** Name two ways to limit decision-tree complexity.

**Solution:** Limit maximum depth and increase minimum samples per leaf. Other controls include minimum samples per split and cost-complexity pruning.

## Exercise 9: SVM

**Question:** What is the role of C in a soft-margin SVM?

**Solution:** C controls the penalty for margin violations. Larger C penalises violations more strongly; smaller C permits more violations for a wider margin.

## Exercise 10: Poisson GLM

**Question:** Why does a log link help a Poisson regression model?

**Solution:** It maps the linear predictor to a positive expected count by exponentiation, ensuring the fitted mean is positive.

## Exercise 11: Threshold

A classifier estimates probabilities [0.2, 0.45, 0.8]. Apply thresholds 0.5 and 0.3.

**Solution:** At 0.5, predictions are [0,0,1]. At 0.3, predictions are [0,1,1]. The threshold changes decisions without changing probability estimates.

## Exercise 12: Leakage

A scaler is fitted on all observations before the data are divided into train and test sets.

**Question:** Why is this a problem?

**Solution:** Information from the held-out observations influences the learned preprocessing parameters. Fit the scaler on training data inside a pipeline and apply its transform to held-out observations. Module 07 develops the wider leakage and validation rules.

## Reflection

Choose one model from the module. Describe its assumptions, the type of target it handles, the role of its important hyperparameters and two reasons its predictions might fail in a new deployment setting.
