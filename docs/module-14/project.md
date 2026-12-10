# Capstone: A reproducible neural-network study

## Project brief

Build and evaluate a neural classifier for the synthetic XOR task or another permitted dataset. The goal is to show a complete learning workflow from mathematical model to experimental evidence. Do not use personal or confidential data.

## Required stages

### 1. Problem framing and baseline
Define the unit, features, target, prediction point and intended interpretation. Describe class balance and create a simple majority or logistic-regression baseline. Explain any reason the baseline cannot represent the data structure.

### 2. Architecture and mathematics
Draw the network. State layer widths, activation functions, output semantics, loss, parameter count and tensor shapes. Derive one output gradient and explain how hidden gradients are propagated through the chain rule.

### 3. Implementation
Implement or reuse the tested NumPy MLP. Include input validation, deterministic initialisation and training history. Verify at least one gradient using a central finite difference. Optionally reproduce the experiment in PyTorch.

### 4. Controlled experiments
Compare at least two hidden widths and two learning-rate or optimiser settings. Keep the data split fixed. Record training and validation losses, classification metrics, parameter count and elapsed time. Include an ablation or sensitivity check.

### 5. Diagnostics
Inspect learning curves, prediction probabilities, a confusion matrix and the decision surface. Identify an underfit or overfit configuration. Check whether non-finite values or unstable updates appear.

### 6. Generalisation and responsible use
Use validation data for model selection and the test set only for final evaluation. Discuss calibration if decisions depend on probabilities. Explain why synthetic XOR results do not demonstrate suitability for a real service or population.

### 7. Reproducibility
Record data generation and seed, split, preprocessing, architecture, initialisation, optimiser, learning rate, batch size, epoch count, regularisation, software versions and hardware. Include a clean command to reproduce tables and plots.

## Acceptance criteria

- [ ] The prediction target and data source are defined.
- [ ] A simple baseline is included.
- [ ] The network architecture and all tensor shapes are documented.
- [ ] Loss and output semantics are correct.
- [ ] One analytical gradient is checked numerically.
- [ ] Model parameters are trained only on training data.
- [ ] Validation data guide model selection; test data are held back.
- [ ] Training and validation curves are interpreted.
- [ ] At least two architecture or optimiser configurations are compared.
- [ ] Results include metrics and a discussion of failure modes.
- [ ] Seeds, environment, settings and commands are recorded.
- [ ] Synthetic limitations and responsible-use considerations are explicit.

## Suggested submission

~~~text
neural-network-capstone/
├── README.md
├── notebooks/
├── src/
├── tests/
└── reports/
    ├── architecture.md
    ├── gradient_check.md
    ├── experiments.md
    └── limitations.md
~~~
