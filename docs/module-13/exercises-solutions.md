# Module 13 exercises and solutions

Attempt each exercise before opening its answer. These are synthetic teaching problems.

## Foundation exercises

### 1. Estimand definition
A county offers a mobile information service to eligible households. Define an ATE with population, treatment, comparison, outcome and follow-up.

**Solution:** For all households meeting pre-specified eligibility at baseline, compare the 90-day service-access outcome under an offer of the mobile service with the same outcome under no offer. The ATE is the average difference in these potential outcomes among the eligible population. State whether the outcome is a binary access indicator or a count and define how it is measured.

### 2. Potential outcomes
A unit has Y(0)=0 and Y(1)=1. What is its individual effect, and why is it not ordinarily observed?

**Solution:** The effect is 1-0=1. Only the outcome corresponding to the treatment actually received is observed for that unit. The other is counterfactual.

### 3. DAG classification
Prior need X affects programme offer A and completion Y. Engagement M is affected by A and affects Y. Identify the confounder and mediator for the total effect of A on Y.

**Solution:** X is a common cause and candidate confounder. M is downstream of A and lies on a causal path, so adjustment for M would block part of the total effect and may create additional bias if mediator-outcome confounding exists.

## Applied exercises

### 4. IPW calculation
A treated observation has propensity 0.20. A control observation has propensity 0.75. Calculate their ATE weights.

**Solution:** Treated weight = 1/0.20 = 5. Control weight = 1/(1-0.75) = 4.

### 5. Effective sample size
Calculate the effective sample size for weights [1, 1, 1, 1] and [1, 1, 8, 1].

**Solution:** ESS = (sum w)^2 / sum(w^2). Equal weights give 16/4 = 4. The second set gives 121/67 ≈ 1.81. Four observations carry about 1.81 equally weighted observations' worth of information under this diagnostic.

### 6. Instrument validity
A local office assigns appointment reminders based on distance. Distance also affects the ability to attend the office. Why may distance fail as an instrument for receiving a support session?

**Solution:** The exclusion restriction is doubtful because distance can affect the outcome through access and travel burden, not solely through support-session take-up. Independence may also fail if residence is associated with other determinants of the outcome.

### 7. Difference-in-differences
Treated outcomes change from 20 to 27; controls change from 18 to 22. Calculate DiD.

**Solution:** (27-20)-(22-18)=7-4=3. A causal interpretation depends on parallel untreated trends and other design assumptions.

### 8. Regression discontinuity
A grant is assigned to applicants scoring at least 60. Name two diagnostics and two assumptions.

**Solution:** Inspect the density of scores around 60 for manipulation and continuity of pre-treatment covariates at the cutoff. Key assumptions include continuity of potential outcomes at the threshold and no precise sorting; treatment assignment must also change at the cutoff.

## Critical reasoning exercises

### 9. AIPW is “doubly robust”
Explain why this phrase does not mean the estimator is assumption-free.

**Solution:** Double robustness concerns consistency under a specified identification framework if either the outcome model or treatment model is correctly specified. It does not solve unmeasured confounding, non-positivity, ill-defined treatment, interference, selection bias or poor measurement.

### 10. Subgroup claims
A study tests 25 subgroups and reports the two largest estimated effects. What concerns should a reviewer raise?

**Solution:** Multiple comparisons, selection after observing results, low subgroup sample sizes, imprecision, poor overlap and non-replication. Subgroups should be pre-specified where possible, with uncertainty and multiplicity-aware interpretation.

### 11. Sensitivity plan
Propose four checks for an observational weighted analysis.

**Solution:** Plot overlap, inspect weight tails and effective sample size, compare standardised mean differences before and after weighting, vary reasonable clipping or model specifications, and use negative controls or unmeasured-confounding sensitivity analysis when credible.

### 12. Communication
Write one sentence that communicates a statistically adjusted association without claiming causality.

**Solution:** “After adjustment for the measured pre-treatment covariates in this model, the treated group had a higher estimated outcome rate; because unmeasured confounding and selection remain plausible, this estimate should not be interpreted as a causal effect.”
