# Capstone: probabilistic modelling for service demand

## Objective

Build a reproducible statistical analysis of synthetic weekly service requests and referral completion. The project demonstrates probability, sampling, inference and Bayesian updating in one coherent workflow.

## Dataset

Create or use the deterministic synthetic dataset in Notebook 12. Each row represents one week and contains:
- week index
- requests received
- referrals initiated
- referrals completed

Do not add real personal data or claim the generated values represent a real programme.

## Required analysis

### Part A: Data validation and exploration

- Check data types, missing values, non-negative counts and completed <= referrals.
- Plot weekly requests and completion proportions.
- Compare the sample mean and variance of weekly request counts.
- Discuss trend, seasonality, dependence and overdispersion.

### Part B: Frequentist estimation

- Estimate the average weekly request count and a 95% t interval.
- Estimate the referral completion proportion.
- State the target population and sampling assumptions.
- Explain what the interval does and does not mean.

### Part C: Bayesian models

For counts y_1,...,y_n, use a Poisson likelihood with Gamma(alpha,beta) prior in shape-rate form:

Posterior: Gamma(alpha + sum(y), beta + n).

For k completions from N referrals, use a Binomial likelihood and Beta(a,b) prior:

Posterior: Beta(a+k, b+N-k).

State prior choices and compare at least two reasonable prior settings. Report posterior means and credible intervals.

### Part D: Posterior predictive analysis

Generate posterior predictive draws for a future week. Describe the predictive distribution and why it includes both parameter uncertainty and outcome variability. Compare predictive ranges with historical observations without treating the past as a guarantee of future demand.

### Part E: Communication

Write a one-page brief with:
1. Decision question and intended audience.
2. Data and synthetic-data statement.
3. Methods and assumptions.
4. Main estimates with uncertainty.
5. Operational interpretation.
6. Limitations and additional data needed.

## Acceptance criteria

- Notebook runs top to bottom with a fixed seed.
- All input validation and model calculations are reproducible.
- Frequentist and Bayesian intervals are labelled and interpreted correctly.
- Gamma uses shape-rate, not shape-scale.
- No personal or confidential data are included.
- Conclusions do not imply causality from descriptive association.
- The report identifies at least three limitations and a practical next step.

## Extension options

Advanced learners may compare Poisson and Negative Binomial models, assess prior sensitivity, use posterior predictive checks, or model varying rates across weeks. Explain why each extension is justified before fitting it.
