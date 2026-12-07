# Module 09 synthetic ensemble dataset

The Module 09 notebooks generate deterministic synthetic regression data using scikit-learn's make_friedman1 utility. The data are designed to compare model families and nonlinear relationships. They are not observations from real communities, programmes or people.

- Target: continuous synthetic outcome.
- Inputs: numeric synthetic features.
- Random seed: fixed in the notebooks.
- Use: teaching, algorithm comparison and reproducibility exercises.
- Prohibited interpretation: no claims about real-world service demand or causal relationships.

All splitting, scaling, tuning and model fitting occur within the training data. The held-out test set is reserved for final evaluation.
