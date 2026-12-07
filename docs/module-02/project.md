# Portfolio project: NumPy linear algebra laboratory

## Project brief

Build a reproducible numerical investigation that demonstrates how linear algebra supports two central machine learning tasks:

1. **Linear regression:** estimate model coefficients by solving a least-squares problem.
2. **Dimensionality reduction:** use singular value decomposition to compute principal components, compress features and reconstruct an approximation.

Use the synthetic service-demand dataset generated in Notebook 03. Do not download or publish confidential operational data. The purpose is to demonstrate mathematical and computational understanding, not to create an operational forecasting system.

## Learning objectives

By completing the project, you should be able to:

- represent observations as a matrix and target values as a vector;
- reason about array dimensions and matrix products;
- solve a regression problem with NumPy least squares;
- calculate residuals and evaluate numerical fit;
- centre and standardise features where appropriate;
- apply SVD to obtain principal directions and component scores;
- calculate explained variance and cumulative explained variance;
- compare low-dimensional reconstructions;
- explain the limits of PCA and linear models.

## Required implementation

### Part A. Data representation and validation

Create at least 200 synthetic observations and at least four numeric features. State the unit of analysis and feature definitions. Confirm dimensions, finite values and data types. Keep the target separate from the feature matrix.

### Part B. Linear regression

1. Split the observations into training and test sets using a reproducible random seed.
2. Add an intercept column to the training design matrix.
3. Fit coefficients using numpy.linalg.lstsq.
4. Report coefficient estimates, intercept, design-matrix rank and singular values.
5. Calculate test predictions without refitting.
6. Report MAE, RMSE and residual plots.
7. Compare coefficient magnitudes with feature scales and discuss collinearity.

Do not fit the model on the test set. Do not interpret coefficients as causal effects.

### Part C. SVD and PCA

1. Fit centring and optional standardisation using training features only.
2. Calculate reduced SVD.
3. Report singular values and explained-variance ratios.
4. Plot cumulative explained variance.
5. Project observations onto two principal directions.
6. Reconstruct training or test observations using one, two and three components.
7. Calculate Frobenius reconstruction error for each retained dimension.
8. Explain how standardisation changes the relative contribution of features.

For a training matrix X-centred with singular values sigma_i:

\[
r_i=\frac{\sigma_i^2}{\sum_j\sigma_j^2}
\]

The first k components retain cumulative variance equal to the sum of the first k ratios.

### Part D. Interpretation

Answer these questions:

1. Which linear algebra operations were required for regression?
2. What do the regression residuals tell you?
3. Was the design matrix full column rank? What does that imply?
4. Which features contribute strongly to each principal direction?
5. How much variance is retained with two components?
6. What information is lost by truncating the representation?
7. Does low reconstruction error imply good target prediction?
8. What numerical or modelling limitations remain?

## Suggested project layout

~~~text
portfolio-module-02/
├── README.md
├── report.md
├── notebooks/
│   └── regression-and-pca.ipynb
├── src/
│   └── analysis.py
├── tests/
│   └── test_analysis.py
└── outputs/
    ├── regression-metrics.json
    └── pca-summary.csv
~~~

## Acceptance criteria

- [ ] At least 200 synthetic observations and four numeric features.
- [ ] Matrix and vector shapes are documented.
- [ ] Least-squares regression is fitted on training data only.
- [ ] Test predictions, MAE and RMSE are reported.
- [ ] Matrix rank and singular values are interpreted.
- [ ] PCA uses training-derived centring and scaling parameters.
- [ ] Explained variance and cumulative explained variance are reported.
- [ ] Reconstruction error is compared for at least three dimensions.
- [ ] Visualisations have titles, labels and units.
- [ ] At least eight automated tests cover valid and invalid inputs.
- [ ] A limitations section distinguishes variance preservation from predictive usefulness.
- [ ] The notebook executes from a clean environment.

## Assessment weighting

| Dimension | Weight |
|---|---:|
| Mathematical explanation and notation | 15% |
| NumPy implementation and shape reasoning | 15% |
| Regression and least-squares analysis | 20% |
| SVD, PCA and reconstruction | 20% |
| Numerical stability and limitations | 10% |
| Visualisation and communication | 10% |
| Reproducibility and automated tests | 10% |

## Stretch tasks

- Implement a small matrix multiplication routine using nested loops and compare it with NumPy.
- Implement power iteration to approximate the leading eigenvector of a symmetric matrix.
- Compare PCA from covariance eigen-decomposition with PCA from SVD.
- Add a ridge-regression extension and explain how regularisation changes the linear system.
- Compare a supervised feature-selection approach with unsupervised PCA.
- Benchmark storage and reconstruction error for low-rank approximations.

## Definition of done

A strong submission explains both the calculations and their purpose. It reports array shapes, documents preprocessing, uses a solver appropriate to the problem, evaluates regression on held-out data and communicates the limitations of PCA. A successful notebook run alone is not sufficient evidence of mathematical understanding.
