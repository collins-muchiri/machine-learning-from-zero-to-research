# Case study: Learning a nonlinear decision boundary

## Scenario

A fictional service team wants to classify whether a request needs a specialist review based on two continuous measurements. The measurements are synthetic, centred near zero and intentionally constructed so that a positive outcome occurs when both inputs have the same sign. This creates an XOR-like pattern. The problem is not intended to represent an actual screening rule.

## Data and target

| Field | Type | Meaning |
|---|---|---|
| x1 | Numeric | Synthetic standardised measurement one |
| x2 | Numeric | Synthetic standardised measurement two |
| specialist_review | Binary target | 1 when x1 and x2 have the same sign, subject to small simulated label noise |

A linear classifier provides a useful baseline. It is not expected to represent the XOR boundary well. A nonlinear MLP with a hidden layer is a more flexible candidate.

## Investigation questions

1. What patterns can a linear classifier express in this feature space?
2. What role do hidden units play in constructing a nonlinear boundary?
3. Which activation is used, and what initialisation scale is appropriate?
4. Does the network reduce training loss? Does validation loss behave similarly?
5. How does hidden width affect parameter count and model capacity?
6. Does the model's probability output appear calibrated? What further evidence would be needed?
7. How sensitive is the result to seed, noise, batch size and learning rate?

## Required comparisons

Compare a majority-class baseline, a logistic regression model and a one-hidden-layer MLP. Use the same train/validation/test split for all candidates. Fit any preprocessing only on training data. Record class balance, accuracy, precision, recall, F1 and a confusion matrix. Plot the decision surface and label it as a synthetic illustration.

## Expected deliverables

- A concise problem and data description.
- A model diagram with input, hidden and output dimensions.
- A forward-pass and backpropagation explanation.
- A gradient-check result for at least one parameter.
- Comparison of the three model families under one evaluation design.
- Training and validation curves.
- A failure analysis for at least one unstable or overfit configuration.
- Reproducibility information and an explicit statement that synthetic XOR performance does not transfer automatically to real service data.

## Responsible use

A real classifier used to determine access to a service needs representative data, transparent outcome definitions, subgroup error analysis, calibration and threshold analysis, privacy safeguards and human oversight. High test accuracy on synthetic data is not evidence of fairness, safety or fitness for an operational decision.
