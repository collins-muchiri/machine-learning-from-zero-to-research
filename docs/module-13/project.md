# Capstone: A reproducible causal evaluation dossier

## Project brief

Design a causal evaluation for a policy, service offer or programme intervention. Use a synthetic example or a dataset with documented provenance, permission and privacy safeguards. The objective is not to produce the largest or most significant effect. It is to demonstrate a defensible path from question to evidence.

## Required dossier

### 1. Target-trial protocol
Specify eligibility, treatment strategies, assignment process, time zero, follow-up, outcomes, causal contrast and analysis population. Distinguish an offer effect from an attendance or adherence effect.

### 2. Causal model
Draw a DAG. Define each variable and its measurement time. Explain candidate confounders, mediators, colliders and variables you deliberately exclude. State what important common causes may remain unmeasured.

### 3. Identification argument
State consistency, conditional exchangeability, positivity and any relevant no-interference assumption. For a quasi-experimental design, explain its design-specific assumptions: IV relevance, independence, exclusion and monotonicity; DiD parallel trends and no anticipation; or RD continuity and no manipulation.

### 4. Estimation
Begin with a descriptive contrast. Then use a design-appropriate estimator. For observational data, compare at least two reasonable approaches, such as outcome regression, IPW and AIPW. Do not select the method solely because it gives the preferred result.

### 5. Diagnostics and uncertainty
Report sample sizes, treatment prevalence, overlap, weight distribution, effective sample size and standardised differences where applicable. Use appropriate uncertainty estimates. Include a sensitivity analysis and at least one negative-control or placebo check when a credible one exists.

### 6. Heterogeneity and decision relevance
Pre-specify a small number of policy-relevant groups. Report subgroup estimates with uncertainty. Explain how effect heterogeneity, implementation capacity, costs and possible harms affect the decision.

### 7. Reproducibility and responsible use
Record data source and snapshot, licence, code revision, software versions, seeds, exclusions, model specifications and analysis procedure. Do not put private or sensitive records in the public repository.

## Acceptance criteria

- [ ] The causal question and target estimand are explicit.
- [ ] Treatment, comparison, outcome, population and follow-up are operationally defined.
- [ ] Time zero is aligned.
- [ ] The DAG is explained and adjustment choices are justified.
- [ ] Identifying assumptions are stated in plain language.
- [ ] The chosen estimator matches the design and estimand.
- [ ] Overlap, balance and influence diagnostics are reported when applicable.
- [ ] Uncertainty and sensitivity analyses are included.
- [ ] Observational association is not presented as proven causation.
- [ ] Distributional effects, ethics and limitations are discussed.
- [ ] Another learner can reproduce the analysis from documented instructions.

## Suggested submission

~~~text
causal-evaluation/
├── README.md
├── protocol.md
├── dag.mmd
├── data/
│   └── DATA_DICTIONARY.md
├── notebooks/
├── src/
├── tests/
└── reports/
    ├── technical_report.md
    ├── diagnostics.md
    └── decision_brief.md
~~~
