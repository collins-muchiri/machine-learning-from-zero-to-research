# Module 11 capstone: Optimisation Benchmarking and Model-Training Decision System

## Objective

Build a reproducible Python project that compares optimisation approaches on controlled mathematical objectives and a small supervised learning task. Use evidence to recommend an optimiser for a stated problem and operational constraint.

The central question is: **Which optimisation method is appropriate for this problem, under these assumptions and computational limits, and what evidence supports the choice?**

## Required components

### 1. Mathematical benchmark functions

Implement and inspect:

- A well-conditioned positive-definite quadratic objective with a known minimiser.
- An ill-conditioned positive-definite quadratic objective with a known minimiser.
- The two-dimensional Rosenbrock function as a non-convex benchmark with a narrow curved valley.

For each function, document its formula, gradient, known solution where available, starting point and numerical limitations.

### 2. Algorithm comparison

Compare suitable methods from:

- Batch gradient descent.
- Mini-batch or stochastic gradient descent.
- Momentum.
- An adaptive first-order method.
- BFGS or L-BFGS.
- Coordinate descent or proximal gradient where the objective structure is appropriate.
- A constrained solver for a constrained version of a problem.

Do not force every algorithm onto every objective. Explain differences in interfaces, assumptions and computational budgets.

### 3. Supervised learning application

Generate a synthetic regression dataset with at least three predictors, a documented data-generating process and a fixed seed. Use a leakage-safe pipeline. Compare at least two solver configurations that support a meaningful comparison. Keep the final test set untouched during selection.

### 4. Hyperparameter search

Define a finite or sampled search space. Compare at least two search strategies under an explicit computational budget. Use a validation protocol appropriate to the data. Record all candidates or enough information to reconstruct the search.

### 5. Multi-objective analysis

Compare predictive error with at least one operational measure such as training time, inference latency or model size. Identify dominated and non-dominated candidates. Explain how a stakeholder requirement changes the final choice.

### 6. Reproducibility

Document Python and dependency versions, random seeds, data-generation steps, command-line instructions, hardware context and known sources of run-to-run variation.

## Required report

The technical report must contain:

1. Problem definition and intended use.
2. Mathematical objectives and constraints.
3. Data-generation method and data dictionary.
4. Algorithm descriptions and selection rationale.
5. Experimental protocol and computational budget.
6. Results tables and labelled visualisations.
7. Convergence and feasibility diagnostics.
8. Hyperparameter-selection procedure.
9. Pareto analysis and recommendation.
10. Limitations, failure cases and reproducibility instructions.

## Suggested submission structure

~~~text
module11-capstone/
├── README.md
├── pyproject.toml or requirements.txt
├── data/
│   └── synthetic_data_generator.py
├── notebooks/
│   ├── 01_benchmark_functions.ipynb
│   ├── 02_optimizer_comparison.ipynb
│   └── 03_model_selection_and_tradeoffs.ipynb
├── src/
│   ├── experiments.py
│   ├── optimization.py
│   └── evaluation.py
├── tests/
│   └── test_experiments.py
└── reports/
    ├── figures/
    ├── results.csv
    └── technical_report.md
~~~

## Acceptance criteria

- All benchmark functions and analytical gradients are checked independently.
- Every comparison states its objective, initialization, settings and stopping rule.
- Solver choice is appropriate to the problem structure.
- Hyperparameter search does not use the final test set.
- The report includes objective values, gradient norms, evaluation counts and time where available.
- Constraint violation is checked for constrained runs.
- Pareto analysis is correct and its objectives are clearly defined.
- The synthetic dataset is reproducible and described.
- All code has tests and all notebooks execute from a clean kernel.
- The technical report explains assumptions, limitations and failed or non-converged runs.
- A second learner can reproduce the main findings using the README instructions.
