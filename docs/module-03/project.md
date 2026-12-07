# Portfolio project: Build gradient descent from scratch with NumPy

## Project brief

Implement and evaluate a multivariable linear regression model trained with full-batch gradient descent. Derive the objective and its gradients, write the algorithm using NumPy, verify the gradient numerically and compare the trained model with a least-squares solution.

This is a first-principles implementation exercise. Do not use a high-level machine learning estimator to perform the training.

## Scenario and data

Use the synthetic service-delivery planning scenario in the [case study](case-study.md). The input features represent outreach activities, staff hours and travel expenditure. The target represents people reached.

Record the data-generation process, random seed, feature units and limitations. A synthetic relationship is suitable for testing an algorithm but does not justify causal claims about a real programme.

## Mathematical specification

Predictions:

$$
\\hat y=Xw+b
$$

Residuals:

$$
r=\\hat y-y
$$

Half mean squared error:

$$
J(w,b)=\\frac{1}{2m}r^Tr
$$

Analytical gradients:

$$
\\nabla_wJ=\\frac{1}{m}X^Tr
$$

$$
\\frac{\\partial J}{\\partial b}=\\frac{1}{m}\\mathbf{1}^Tr
$$

Update equations:

$$
w_{t+1}=w_t-\\alpha\\nabla_wJ
$$

$$
b_{t+1}=b_t-\\alpha\\frac{\\partial J}{\\partial b}
$$

## Required functions

Implement or use the reusable module functions:

| Function | Responsibility |
|---|---|
| predict | Compute matrix-based predictions |
| linear_regression_loss | Compute half-MSE |
| linear_regression_gradients | Derive weight and bias gradients |
| linear_regression_gradient_descent | Train parameters and record diagnostics |
| numerical_gradient | Estimate the gradient independently |
| gradient_check | Compare analytical and numerical gradients |
| mean_absolute_error | Calculate mean absolute test error |
| mean_squared_error | Calculate mean squared test error |
| r2_score | Calculate coefficient of determination |

Review the implementations in src/module03. Explain the mathematical role of each component in the report.

## Required experiments

### Experiment 1. Baseline and data preparation

- Generate a reproducible synthetic dataset.
- Split into training and test sets before fitting preprocessing.
- Calculate scaling statistics from training features only.
- Apply the training scaling to both sets.
- Record shapes and units.

### Experiment 2. Analytical gradients

- Derive the gradients on paper.
- Calculate loss and gradients at a selected parameter vector.
- Explain the dimensions of every matrix and vector.

### Experiment 3. Gradient checking

- Compare analytical and numerical gradients at the initial parameters.
- Repeat at a second non-trivial parameter vector.
- Report absolute and relative error and the tolerance.
- Demonstrate that a deliberately incorrect gradient fails the check.

### Experiment 4. Learning-rate comparison

Compare at least three positive learning rates. Plot training loss against updates. Describe slow progress, stable convergence, overshooting or divergence. Do not silently discard a failed run.

### Experiment 5. Least-squares benchmark

Use the Module 02 least-squares implementation on the same training data. Compare parameters and predictions. Explain that standardisation changes parameter units, so compare predictions or convert coefficients back to original feature units before interpreting them.

### Experiment 6. Held-out evaluation

Report test MAE, MSE and R². The test set must not influence the gradient updates, learning-rate selection or feature-scaling statistics.

## Acceptance criteria

The project is accepted when:

- The notebook executes from top to bottom with a fixed random seed.
- Analytical gradients match central finite differences within a documented tolerance.
- The loss decreases for a documented stable learning-rate experiment.
- Invalid shapes, non-finite inputs and inappropriate learning rates are handled clearly.
- The final predictions agree closely with the least-squares reference on the same objective.
- Test metrics are reported on data not used for training.
- Automated tests cover correct results and invalid inputs.
- The report discusses numerical conditioning, feature scaling, correlation, generalisation and limitations.

## Suggested repository layout

~~~text
module-03-gradient-descent/
├── README.md
├── notebooks/
│   ├── 07_functions_and_derivatives.ipynb
│   ├── 08_gradients_and_computational_graphs.ipynb
│   └── 09_gradient_descent_linear_regression.ipynb
├── src/module03/
│   ├── calculus.py
│   ├── gradients.py
│   ├── optimisation.py
│   └── evaluation.py
├── tests/
│   ├── test_module03_calculus.py
│   ├── test_module03_gradients.py
│   ├── test_module03_optimisation.py
│   └── test_module03_evaluation.py
└── reports/
    └── model_evaluation.md
~~~

## Submission checklist

- [ ] All notebook cells execute.
- [ ] Mathematical derivations are included in the report.
- [ ] The gradient check passes at two parameter vectors.
- [ ] A deliberately wrong gradient is detected.
- [ ] Learning-rate comparisons include a plot and explanation.
- [ ] Least-squares results are compared on equivalent data.
- [ ] Test metrics are reported.
- [ ] Unit tests pass.
- [ ] Limitations and responsible-use considerations are documented.

## Reflection

1. Why is gradient descent useful when a closed-form solution is not convenient?
2. What information does the Hessian add to a gradient?
3. How does scaling change the geometry of the optimisation problem?
4. What evidence would be needed before using this model to support a real resource-allocation decision?
