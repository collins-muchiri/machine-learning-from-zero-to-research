# Case study: Optimising a fictional service-delivery model

## Scenario

A fictional public service programme records outreach activities, staff hours, travel expenditure and the number of people reached. The programme team wants a transparent baseline model that estimates service reach from the operational inputs.

This is a teaching scenario using synthetic data. It is not evidence about a real programme, a real community or a causal relationship.

## Learning goals

- Translate a practical question into a regression objective.
- Identify model inputs, target and assumptions.
- Derive the loss and its gradients.
- Implement gradient descent and inspect convergence.
- Compare the iterative result with least squares.
- Explain why an observational model does not establish causality.

## Data dictionary

| Variable | Role | Unit | Interpretation |
|---|---|---|---|
| Outreach activities | Feature | Count | Number of activities delivered in a period |
| Staff hours | Feature | Hours | Staff time recorded for the period |
| Travel expenditure | Feature | KES | Recorded travel spend |
| People reached | Target | People | Count of people reached in the period |

The synthetic data generator should include noise and plausible ranges. The project must document the random seed, sample size, feature-generation process and limitations.

## Problem formulation

The model is:

$$
\\hat y_i=b+w_1x_{i1}+w_2x_{i2}+w_3x_{i3}
$$

The objective is half mean squared error:

$$
J(w,b)=\\frac{1}{2m}\\sum_{i=1}^{m}(\\hat y_i-y_i)^2
$$

The team wants parameters that minimise training loss while preserving a held-out test set for evaluation.

## Discussion: what can calculus tell us?

The partial derivative for a parameter describes the local sensitivity of loss to that parameter. The gradient combines these sensitivities. Gradient descent updates parameters opposite the gradient. A falling training loss indicates that the algorithm is reducing its objective on the training data.

However, the fitted coefficients are associations in this synthetic predictive setup. They do not prove that increasing expenditure or staff hours causes a corresponding change in people reached. Confounding, operational selection, measurement quality and capacity constraints would need further investigation in a real programme.

## Investigation tasks

### Task 1. Data understanding

Describe the observational unit, feature units, target, synthetic data-generating process and expected limitations. Plot feature distributions and feature relationships.

### Task 2. Mathematical derivation

Derive the half-MSE loss. Show that the weight gradient is $X^T(Xw+b-y)/m$ and that the bias gradient is the mean residual.

### Task 3. Implementation

Implement prediction, loss, analytical gradients, gradient descent and evaluation metrics. Include input validation and automated tests.

### Task 4. Optimisation experiments

Compare at least three learning rates. For each, report the final training loss, update count, convergence behaviour and any divergence. Explain why standardising features using training data can improve optimisation.

### Task 5. Verification

Use central finite differences to check the analytical gradient at the initial parameter vector and at a second point. Include the relative error and tolerance.

### Task 6. Benchmark

Compare gradient descent with the Module 02 least-squares implementation using the same training data and design matrix. Investigate any discrepancy in predictions and parameter estimates.

### Task 7. Interpretation

Report test MAE, MSE and R². Discuss the meaning of each metric, the synthetic nature of the data, potential confounding and why the model should not be used directly for resource allocation without domain review.

## Group discussion

1. Which features might be difficult to interpret because their scales differ?
2. What happens when two input features are strongly correlated?
3. Why should preprocessing be fitted on training data only?
4. What would a programme manager need to know before acting on this prediction?
5. What fairness, privacy and accountability questions would arise if the scenario used real beneficiary data?

## Expected outputs

- A reproducible notebook.
- A tested NumPy implementation.
- A gradient-check report.
- A learning-rate comparison.
- A least-squares benchmark.
- A two-page interpretation and limitations brief.
