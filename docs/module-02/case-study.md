# Case study: Service-demand modelling and feature compression

## Scenario

A fictional planning unit receives monthly summaries from service points. Each record describes one site-month, with measurements such as attendance, active service days, rainfall, outreach events and previous-period demand. Analysts want to understand relationships among these measurements, estimate a numerical demand indicator and reduce correlated features for exploratory analysis.

All data in the notebooks are synthetic and created for teaching. They do not describe real facilities or programme participants.

## Part 1: Represent the data

Treat each site-month as one observation. Let the feature matrix X contain four numeric inputs:

- population served,
- active service days,
- rainfall,
- previous-period demand.

Each row is one site-month and each column is one feature. The target y is the following period's kit demand. The expected shapes are X: (n, 4) and y: (n,).

## Part 2: Linear regression

A linear model predicts:

\[
\hat y=Xw+b
\]

Add a column of ones to form a design matrix and solve the least-squares problem with NumPy. Compare predicted and observed values using residuals, mean absolute error and root mean squared error. Inspect coefficients and discuss their scale and limitations.

Questions:
1. Do larger coefficients necessarily mean a feature is more important when units differ?
2. What happens if two features are nearly duplicates?
3. Is the linear relationship necessarily causal?
4. What evidence would be needed before using the model operationally?

## Part 3: Dimensionality reduction

The four input features may be correlated. Centre and standardise them when the chosen PCA analysis requires comparable feature scales. Apply SVD and retain the leading components.

Review:
- singular values and explained variance ratios,
- cumulative explained variance,
- two-dimensional scores,
- reconstruction error using one, two and three components.

Questions:
1. Which original features contribute strongly to each principal direction?
2. Does high explained variance mean that the components are useful predictors of demand?
3. What information is lost when lower components are discarded?
4. Would standardisation change the component directions? Why?

## Part 4: Interpretation and governance

A mathematical decomposition does not determine what the features mean in context. Verify definitions, units, timing and measurement quality. Avoid interpreting a component as a causal factor or a normative category. A low-dimensional chart can hide within-group variation and unusual cases.

## Required output

Produce a technical note with:
1. data shape and feature definitions;
2. equations and array dimensions;
3. regression coefficient estimates and residual metrics;
4. a plot comparing observed and predicted values;
5. PCA explained-variance table and score plot;
6. reconstruction error by retained dimension;
7. limitations, assumptions and recommended next steps.

## Facilitator extension

Ask learners to compare PCA after centring only with PCA after standardising. Discuss how units affect covariance and how a domain decision can influence components. Then ask learners to compare PCA with a supervised feature-selection approach. The goal is to recognise that dimensionality reduction is a modelling choice, not an automatic improvement.
