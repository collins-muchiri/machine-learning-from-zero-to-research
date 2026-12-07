# Module 06 worked examples

## 1. Linear regression prediction

Suppose a fitted model is:

y_hat = 12 + 0.8 x_1 - 1.5 x_2.

For x_1=10 and x_2=2:

y_hat = 12 + 0.8(10) - 1.5(2) = 17.

The coefficients describe the fitted prediction equation. They do not prove that changing x_1 or x_2 causes the outcome to change.

## 2. Residual and squared error

If the observed target is 20 and the prediction is 17, the residual y - y_hat is 3. Its squared error is 9. Squaring makes large errors count more heavily than small errors in least squares.

## 3. Ridge and lasso penalties

For coefficients beta=(2,-1,0.5), the L1 penalty is:

|2| + |-1| + |0.5| = 3.5.

The squared L2 penalty is:

2^2 + (-1)^2 + 0.5^2 = 5.25.

These are penalty terms, not model error by themselves. The regularisation strength alpha controls how strongly they contribute to the objective. In practice, standardise features inside the training pipeline before applying a coefficient penalty.

## 4. Logistic probability

For a logit score z=0, the sigmoid probability is 0.5. For z=log(3), the probability is:

p = 1/(1+exp(-log(3))) = 3/4 = 0.75.

A predicted probability of 0.75 does not by itself determine the final action. A threshold and decision context are required.

## 5. K-nearest neighbours distance

For x=(1,2) and z=(4,6), Euclidean distance is:

sqrt((4-1)^2 + (6-2)^2) = sqrt(9+16) = 5.

If the two features use very different measurement scales, the feature with larger numeric units can dominate distance. Standardisation is usually important.

## 6. Naive Bayes with a simple count table

Suppose a class C has prior probability 0.4. Two binary features are observed. Under a conditional independence assumption, with P(A=1|C)=0.7 and P(B=1|C)=0.6:

P(A=1,B=1|C) = 0.7 × 0.6 = 0.42.

The assumption allows factorisation; it may not reflect the true feature relationship. Bayes' rule also requires comparing the likelihood under alternative classes and their priors.

## 7. Gini impurity

A node has 6 positive and 4 negative records. Its class proportions are 0.6 and 0.4:

G = 1 - (0.6^2 + 0.4^2) = 0.48.

A split is attractive when its weighted child impurity is lower than the parent impurity. The tree chooses a split based on the training data and split criterion.

## 8. SVM margin and C

A larger C penalises margin violations more strongly. A smaller C allows more violations in exchange for a wider margin. The best trade-off depends on the data and must be chosen with a valid model-selection procedure.

For an RBF kernel, increasing gamma makes each observation's influence more local. A very large gamma can create a highly irregular boundary.

## 9. Poisson regression

For a Poisson GLM with log link:

log(lambda) = beta_0 + beta_1 x.

Therefore lambda = exp(beta_0 + beta_1 x), which is positive. A one-unit increase in x multiplies the expected count by exp(beta_1), holding other model inputs fixed. This is a model-based association, not necessarily a causal effect.

## 10. Threshold and decision costs

Suppose a model estimates completion probability 0.38. At threshold 0.5, the model predicts class 0. At threshold 0.3, it predicts class 1. The probability did not change; only the decision rule changed.

A threshold should reflect the consequences of the two error types, the intended use and operational constraints. Do not choose it solely to maximise accuracy.

## 11. Calibration interpretation

If 100 comparable predictions are each near 0.8, a calibrated model should have roughly 80 positive outcomes across a sufficiently large set of such predictions. Calibration is a population-level property, not a guarantee about one individual prediction.

## 12. Generalisation

A model can achieve near-zero training error by memorising a small dataset. A simple baseline may perform worse on training examples but better on unseen examples. Model complexity should be assessed using data that were not used to fit or repeatedly tune the model. Module 07 covers rigorous validation strategies.



## Complete worked walkthroughs

### Walkthrough A: Calculate a logistic probability and make a threshold decision

A fitted logistic model assigns a case a probability of 0.72 for the positive class. With a threshold of 0.50, the predicted class is positive because 0.72 is greater than 0.50. With a threshold of 0.80, the same case is predicted negative.

The probability estimate has not changed; only the decision rule has changed. Lowering a threshold usually increases the number of positive predictions. This can increase recall while also increasing false positives. The appropriate threshold depends on the operational costs, available review capacity and consequences of each error.

For a real evaluation, choose the threshold using training or validation evidence that reflects the intended decision. Do not repeatedly adjust it after inspecting the final test labels. Module 07 develops the evaluation methods for that work.

**Check:** A probability of 0.72 does not mean that the model is 72% accurate on this single case. Calibration is assessed across groups of predictions.

### Walkthrough B: Calculate Gini impurity and weighted split impurity

A parent node contains 10 observations: six positive and four negative.

Gini impurity = 1 - (0.6 squared + 0.4 squared) = 1 - (0.36 + 0.16) = 0.48.

A candidate split creates:
- Left child: four positive and zero negative observations. Its Gini impurity is 0.
- Right child: two positive and four negative observations. Its class proportions are 1/3 and 2/3, so its Gini impurity is 1 - (1/9 + 4/9) = 4/9 ≈ 0.444.

The weighted child impurity is (4/10 × 0) + (6/10 × 0.444) ≈ 0.267. The impurity reduction is 0.48 - 0.267 = 0.213. A tree can compare this reduction with other candidate splits.

**Check:** A split score is a training criterion. A large impurity reduction does not prove that the split will improve performance on new observations.
