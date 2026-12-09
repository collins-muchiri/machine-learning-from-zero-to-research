# Module 13 lessons: Causal Machine Learning

The running example is a fictional service programme offering an additional case-management session. Notebook data are synthetic. They illustrate methods, not the performance of any real organisation or population.

## Lesson 01: Prediction, association and causal questions

### Learning objectives
Distinguish a prediction target from an intervention effect; identify the treatment, outcome, unit and time zero; and rewrite a vague causal question as a target estimand.

### Start with the problem
A prediction model might estimate which applicants are most likely to complete a service. A programme manager may then ask whether offering an additional session increases completion. These are not the same task. The first forecasts outcomes. The second compares outcomes under two possible actions.

A predictive association such as “people who attended more sessions completed more often” does not show that adding a session caused completion. People who attend extra sessions may differ in motivation, availability, baseline need or case complexity. These differences may affect both attendance and the outcome.

### Terms and notation
- **Treatment or exposure (A):** the intervention being compared.
- **Outcome (Y):** the result of interest.
- **Unit:** the person, household, clinic or other entity receiving or not receiving the intervention.
- **Time zero:** the point at which eligibility, treatment assignment and follow-up begin.
- **Estimand:** the precisely defined quantity the study seeks to learn.
- **Counterfactual:** an outcome under an alternative treatment condition that may not have occurred.

A precise question names the population, intervention, comparator, outcome, follow-up period and summary contrast. For example: “Among eligible applicants enrolled in April, what is the average difference in 90-day completion probability if all are offered one additional session versus if none are offered it?”

### Formal target
For binary treatment A, let Y(1) be the outcome that would occur under treatment and Y(0) the outcome under control. The average treatment effect is:

\[
ATE = E[Y(1)-Y(0)].
\]

This expression defines the target estimand. It is not calculated by subtracting two recorded columns without a design argument. Each unit reveals only the outcome corresponding to the treatment actually received.

### Worked example
Suppose a synthetic population has average potential completion rates of 0.62 under an offer and 0.54 without an offer. The population ATE is 0.62 - 0.54 = 0.08, or eight percentage points. This is not an eight per cent relative increase. In real data, both averages are not jointly observed for each person; a study design and assumptions are needed.

### Guided practice
Rewrite “Does training work?” by specifying the eligible population, exact training offer, comparison condition, outcome definition, follow-up window and effect summary.

### Knowledge check
1. Why is prediction not a substitute for an intervention effect?
2. What is the estimand in the example?
3. Why is Y(0) missing for a treated individual?

**Answer guidance:** Prediction concerns observed outcomes conditional on features; the estimand is an eight percentage-point average difference; only the potential outcome matching observed treatment is revealed for each unit.

### Common mistakes and limits
Do not define treatment using future attendance if the operational decision is whether to offer an invitation at baseline. Do not change the outcome or follow-up window after looking at results. An ill-defined intervention has no single interpretable causal effect.

**Further study:** Hernán and Robins, *Causal Inference: What If*, Chapters 1–3.

---

## Lesson 02: Potential outcomes and treatment-effect estimands

### Learning objectives
Define potential outcomes, consistency, ATE, ATT and CATE; explain the fundamental problem of causal inference; and distinguish a group average from an individual response.

For unit i, imagine two possible outcomes: Yᵢ(1), if treated, and Yᵢ(0), if untreated. The individual causal effect is Yᵢ(1) - Yᵢ(0). Ordinary data reveal only one of these outcomes for each unit. This is the **fundamental problem of causal inference**.

The most common estimands answer different questions:

\[
ATE = E[Y(1)-Y(0)], \qquad ATT = E[Y(1)-Y(0)\mid A=1].
\]

The ATE averages across the target population. The ATT averages among units that actually received treatment. A conditional average treatment effect is:

\[
CATE(x)=E[Y(1)-Y(0)\mid X=x].
\]

Here X denotes pre-treatment characteristics. A CATE is a conditional average, not a guaranteed response for an individual.

### Consistency and treatment versions
Consistency links the observed outcome to the potential outcome under the treatment actually received: Y = A Y(1) + (1-A)Y(0), under the relevant assumptions. “Received programme support” may hide very different versions: one phone call, a home visit or six months of support. Define the intervention sufficiently well to make the contrast meaningful.

### Worked example
For 100 eligible units, suppose 40 receive treatment. The ATE averages the potential-outcome contrast across all 100; the ATT averages it among the 40 treated. If high-need applicants are more likely to receive treatment, ATT and ATE can differ even when the overall treatment effect is positive.

### Guided practice
Create a two-row potential-outcome table for one treated and one untreated fictional unit. Mark the observed potential outcome and the missing counterfactual. Explain why ordinary records cannot complete both columns.

### Knowledge check
- Does CATE describe an individual response with certainty?
- Can ATT differ from ATE?
- What problem arises when “treatment” has multiple inconsistent versions?

**Answer guidance:** CATE is a conditional average; ATT can differ because the treated population differs; multiple versions can undermine a clear consistency interpretation.

### Common mistake
Do not report a model's predicted difference for each row as a known individual treatment effect.

---

## Lesson 03: Directed acyclic graphs and adjustment logic

### Learning objectives
Draw a directed acyclic graph (DAG), identify common causes and distinguish confounders, mediators and colliders.

A DAG uses nodes for variables and arrows for hypothesised direct causal relationships. “Acyclic” means that following directed arrows cannot return to the starting node. The graph encodes a causal model; it is not a correlation map automatically discovered from the data.

Consider prior need X affecting programme offer A and completion Y. The path A ← X → Y is a **backdoor path**: a non-causal association connecting treatment and outcome through a common cause. Conditioning on an adequate measured X can block this path under the assumed graph.

### Three roles
- A **confounder** is a common cause of treatment and outcome.
- A **mediator** lies on a causal path from treatment to outcome. Adjusting for it generally removes part of the total effect.
- A **collider** is caused by two variables. Conditioning on it can open a non-causal path and create selection bias.

~~~mermaid
flowchart LR
  X[Prior need] --> A[Programme offer]
  X --> Y[Completion]
  A --> Y
  A --> M[Engagement]
  M --> Y
  U[Unmeasured motivation] --> M
  U --> Y
~~~

For the total effect of A on Y, prior need is a candidate confounder. Engagement is a mediator, so controlling for it changes the target toward a direct-effect question and requires additional assumptions. If selection S is caused by both A and Y, conditioning on S may induce bias.

### Adjustment is a design decision
Do not put every available column into a regression. Identify which variables occur before treatment, which are causes of treatment and outcome, and which are descendants of treatment. A variable's role depends on the causal question and graph.

### Worked example
Suppose programme offer depends on prior need, and prior need also predicts completion. A model comparing treated and untreated people without accounting for need can mix the programme effect with baseline differences. A graph makes the assumed route of bias visible before selecting an estimator.

### Guided practice
Draw a DAG for a job-placement intervention. Include prior work experience, offer, attendance, completion and a selection variable representing “still contactable at 90 days”. Explain what you would adjust for and why.

### Knowledge check
1. Why is a collider not simply another confounder?
2. Why might adjustment for attendance be inappropriate for the total effect of an offer?
3. Can a DAG be proven correct by a high model R-squared?

**Answer guidance:** Collider conditioning can open a path; attendance is post-treatment and may mediate the effect; predictive fit does not validate causal structure.

---

## Lesson 04: Confounding, selection and measurement bias

### Learning objectives
Explain confounding, selection bias, collider bias, measurement error and the role of unmeasured confounding.

**Confounding** occurs when a common cause of treatment and outcome creates a non-causal component in their observed association. **Selection bias** occurs when the analysed sample is selected in a way that distorts the treatment-outcome relationship. **Measurement bias** occurs when variables are recorded inaccurately or differently across groups.

These mechanisms are not interchangeable. A larger sample reduces some random error; it does not automatically remove systematic bias.

### Numerical illustration
Imagine two baseline-need groups. High-need applicants have a 70% treatment rate and a 40% completion rate. Low-need applicants have a 20% treatment rate and a 75% completion rate. If treatment has no effect within either group, crude treatment and completion rates can still differ because the groups have different baseline composition. This is confounding by need.

### Why “more controls” can make things worse
Adjustment for a post-treatment mediator can block part of the causal pathway. Adjustment for a collider can open a path that was previously closed. Restricting analysis to cases with complete follow-up may create selection bias when observation depends on treatment and outcome.

### Practical audit
For each candidate covariate, record its measurement time, causal role, missingness process and source. Ask whether treatment can affect it. Investigate whether inclusion depends on a common consequence of exposure and outcome. State what is not measured.

### Guided practice
List three plausible unmeasured causes of both programme assignment and completion. For each, state the direction of bias only if you can justify it; otherwise explain why the direction is ambiguous.

### Knowledge check
- Does a large sample remove confounding?
- Why can conditioning on “still employed” induce selection?
- What does differential measurement mean?

**Answer guidance:** No; selection on a common consequence may create an association; differential measurement means variable accuracy or recording differs across groups.

---

## Lesson 05: Randomised experiments and target-trial thinking

### Learning objectives
Explain random assignment, intention-to-treat, adherence, attrition, contamination and the components of a target trial.

When treatment assignment is random, measured and unmeasured baseline characteristics are independent of assignment in expectation. This supports identification of an intention-to-treat effect. Randomisation does not guarantee that realised groups are identical in a finite sample, nor does it prevent attrition, non-compliance, measurement errors or interference.

### Define the trial before analysing data
A target-trial protocol specifies eligibility criteria, treatment strategies, assignment procedure, time zero, outcome and follow-up period, causal contrast, and analysis plan. In observational data, emulation requires aligning eligibility, treatment classification and time zero. Starting follow-up later for one group can create immortal-time and selection biases.

### Intention-to-treat versus treatment received
The intention-to-treat (ITT) effect compares groups by randomised assignment, regardless of later adherence. It estimates the effect of assignment to the strategy. Comparing people who adhered with people who did not is not automatically randomised: adherence may depend on prognosis.

### Worked example
A service randomly offers an additional appointment to 200 eligible applicants. The outcome is completion within 90 days. Analyse the completion difference by offer assignment first. Report take-up and contamination separately. Do not silently redefine treatment as “attended the appointment” after randomisation.

### Guided practice
Write a one-page target-trial protocol for an intervention that provides transport vouchers. Specify time zero and outcome follow-up, and identify one way time-zero mismatch could bias an observational emulation.

### Knowledge check
- What effect does ITT target?
- Does randomisation remove bias caused by differential loss to follow-up?
- Why must time zero align across groups?

**Answer guidance:** ITT targets assignment; attrition may still bias observed outcomes; misaligned time zero can create selection and immortal-time bias.

---

## Lesson 06: Propensity scores, matching and weighting

### Learning objectives
Define the propensity score, explain matching and weighting, estimate treatment probabilities and diagnose overlap and balance.

The **propensity score** is the conditional probability of receiving treatment given measured pre-treatment covariates:

\[
e(X)=P(A=1\mid X).
\]

Under conditional exchangeability, positivity and consistency, conditioning on the true propensity score balances measured covariates in expectation. Estimating a score does not prove that unmeasured confounding is absent.

### Overlap and positivity
For each covariate pattern in the target population, there must be a non-zero probability of either treatment condition. In practical terms, treated and untreated units need comparable support in X. Scores near zero or one can produce very large inverse-probability weights and unstable estimates.

### Inverse-probability weights
For an ATE analysis, treated units receive weight 1/e(X) and controls receive weight 1/(1-e(X)). The weights create a pseudo-population in which measured covariates can be balanced. A normalised (Hájek) estimator divides each weighted outcome sum by the total weight in that arm.

### Worked calculation
A treated unit with estimated propensity 0.25 has weight 1/0.25 = 4. A control unit with propensity 0.80 has weight 1/(1-0.80) = 5. A unit unlikely to receive its observed treatment is upweighted. A score of 0.001 creates a weight of 1,000; clipping changes the estimator and must be reported.

### Diagnostics before effect interpretation
Plot propensity distributions by arm. Report score range, weight tails and effective sample size. Compare standardised mean differences before and after weighting. A small difference is a useful diagnostic, not proof that all bias has been removed.

### Matching
Matching pairs or groups of treated and control units with similar scores or covariates. It changes the analysed sample and may target an effect among matched treated units rather than the original population ATE. Report discarded units and the target population.

### Guided practice
Run Notebook 38. Compare raw and weighted standardised mean differences. Identify the feature with the largest residual imbalance and explain why a balanced score model can still be causally wrong.

### Knowledge check
- What does a propensity score estimate?
- Why can extreme weights be unstable?
- Does a score model's high AUC imply good covariate balance?

**Answer guidance:** It estimates treatment probability conditional on measured pre-treatment covariates; extreme weights increase variance; discrimination and balance are different objectives.

---

## Lesson 07: Outcome regression and doubly robust estimation

### Learning objectives
Explain standardisation, inverse-probability weighting and augmented inverse-probability weighting (AIPW); distinguish nuisance prediction from causal identification.

Outcome regression models expected outcomes under treatment and control as functions of pre-treatment covariates. Standardisation predicts each unit's outcome under both treatment values and averages the difference. This requires an adequately specified outcome model and causal identification assumptions.

AIPW combines outcome predictions with a propensity model. Its estimating score for unit i is:

\[
\psi_i=\hat m_1(X_i)-\hat m_0(X_i)
+\frac{A_i(Y_i-\hat m_1(X_i))}{\hat e(X_i)}
-\frac{(1-A_i)(Y_i-\hat m_0(X_i))}{1-\hat e(X_i)}.
\]

The sample mean estimates the ATE under the relevant assumptions. It is commonly called doubly robust because consistency can hold if either the outcome regression or propensity model is correctly specified, provided the causal assumptions and regularity conditions hold. It is not robust to both models being wrong or to unmeasured confounding.

### Cross-fitting
Flexible machine-learning nuisance models can overfit the same observations used to calculate the causal score. Cross-fitting trains nuisance models on other folds and produces out-of-fold predictions for each unit. This reduces certain overfitting and empirical-process concerns; it does not replace identification assumptions or careful model selection.

### Worked example
If predicted outcomes under treatment and control are 0.70 and 0.60, the outcome-model contrast is 0.10. The AIPW score then adds residual corrections weighted by inverse propensity. Calculate each component separately before interpreting the average.

### Practical warnings
Check covariate overlap before fitting AIPW. Report clipping, model choices, folds, random seeds and balance diagnostics. If propensity estimates are extreme, correction terms can dominate. “Doubly robust” does not mean “assumption-free”.

### Guided practice
Compare Notebook 38's unadjusted difference, IPW and cross-fitted AIPW estimates against the known simulated ATE. Change outcome-model complexity and observe that more flexibility need not improve every finite-sample estimate.

### Knowledge check
- Which two nuisance functions are estimated?
- What does double robustness protect against?
- What does cross-fitting change?

**Answer guidance:** The propensity and conditional outcome models; one of these may be misspecified under the stated theory; cross-fitting separates nuisance fitting from score evaluation across folds.

---

## Lesson 08: Instrumental variables

### Learning objectives
Define an instrument, explain relevance, independence, exclusion and monotonicity, and calculate a Wald ratio.

An **instrument Z** changes the probability of treatment A but affects outcome Y only through treatment, under the relevant assumptions. A valid instrument can help with unmeasured confounding, but finding and defending an instrument is difficult.

For binary Z and A, the Wald ratio is:

\[
\widehat{\tau}_{IV}=
\frac{E[Y\mid Z=1]-E[Y\mid Z=0]}
{E[A\mid Z=1]-E[A\mid Z=0]}.
\]

The numerator is the reduced-form effect of the instrument on the outcome. The denominator is the first-stage effect on treatment.

### Assumptions
- **Relevance:** the instrument changes treatment probability.
- **Independence:** instrument assignment is independent of potential outcomes and treatment response, possibly conditional on covariates.
- **Exclusion:** the instrument affects the outcome only through treatment.
- **Monotonicity:** no unit responds to the instrument by moving treatment in the opposite direction, for the standard complier interpretation.

Under these assumptions, the ratio has a local interpretation for compliers, not necessarily the population ATE. A weak first stage creates unstable ratios and requires special inference.

### Worked calculation
If the instrument changes the outcome mean by 0.06 and treatment uptake by 0.20, the Wald ratio is 0.06/0.20 = 0.30. This is not an effect for every person; under the assumptions it is interpreted as a complier average effect on the outcome scale.

### Guided practice
Imagine a reminder letter intended to increase programme take-up. Explain why distance to an office may be a questionable instrument if it also changes access to other services.

### Knowledge check
- Which assumption rules out a direct Z-to-Y path?
- Why is a strong first stage not enough?
- Who is the IV effect often about?

**Answer guidance:** Exclusion; independence and exclusion must also hold; compliers under the standard binary-instrument assumptions.

---

## Lesson 09: Difference-in-differences

### Learning objectives
Calculate a two-by-two difference-in-differences (DiD) estimate and explain parallel trends, anticipation, spillovers and staggered adoption concerns.

DiD compares the before-to-after outcome change in a treated group with the same period change in a comparison group. It removes common time changes under the parallel-trends assumption.

\[
\widehat{\tau}_{DiD}=
(\bar Y_{T,post}-\bar Y_{T,pre})
-(\bar Y_{C,post}-\bar Y_{C,pre}).
\]

### Numerical example
The treated group's outcome rises from 50 to 61, a change of 11. The comparison group's outcome rises from 48 to 53, a change of 5. The DiD estimate is 11 - 5 = 6 units. This is an effect estimate only if the untreated trend for the treated group would have followed the comparison trend.

### What must be examined?
Use multiple pre-treatment periods to assess whether trends are plausibly similar. Parallel pre-trends are useful evidence but cannot prove post-treatment parallel trends. Check treatment timing, anticipation, changing composition, concurrent policies, spillovers and outcome measurement. With staggered timing and heterogeneous effects, conventional two-way fixed-effects estimates can combine comparisons in problematic ways; use estimators designed for the adoption structure.

### Guided practice
Run Notebook 39's DiD example. Add a pre-treatment trend difference and assess how the estimate changes. State which assumption has become less plausible.

### Knowledge check
- Why subtract the control group's change?
- Do parallel pre-trends prove the identifying assumption?
- Why can staggered adoption require more careful estimators?

**Answer guidance:** The control change approximates the common untreated trend; no, it cannot prove post-period counterfactual trends; timing and treatment-effect heterogeneity can create problematic comparisons.

---

## Lesson 10: Regression discontinuity designs

### Learning objectives
Explain a running variable, cutoff, sharp and fuzzy regression discontinuity (RD), local estimation and bandwidth sensitivity.

An RD design uses a rule that changes treatment probability at a known threshold. Units just above and below the cutoff may be comparable if potential outcomes would otherwise vary smoothly through that threshold and individuals cannot precisely manipulate assignment.

A **sharp RD** assigns treatment deterministically at the cutoff. A **fuzzy RD** changes treatment probability rather than treatment status perfectly. The local effect is identified at the cutoff; extrapolation to the whole population requires additional assumptions.

### Local linear estimation
Fit separate local linear regressions on each side of the cutoff using observations inside a chosen bandwidth. The difference between fitted intercepts estimates the discontinuity. A triangular kernel gives greater weight to observations nearer the cutoff. The bandwidth affects bias and variance, so report sensitivity to reasonable alternatives and use robust inference in a complete empirical study.

### Threats and diagnostics
Check for sorting or manipulation around the threshold, discontinuities in pre-treatment covariates, other rules changing at the same cutoff, heaping in the running variable and sensitivity to bandwidth and polynomial order. Do not use a high-order global polynomial as a substitute for design checks.

### Guided practice
In Notebook 39, vary the bandwidth used by the local-linear teaching function. Explain why an estimate that changes substantially is a warning rather than a reason to select the most attractive value.

### Knowledge check
- What is the treatment-assignment rule in sharp RD?
- Where does the estimate apply most directly?
- What would manipulation around the cutoff threaten?

**Answer guidance:** Treatment changes deterministically at the threshold; the local population near the cutoff; continuity and comparability near the threshold.

---

## Lesson 11: Heterogeneous effects and sensitivity analysis

### Learning objectives
Distinguish effect heterogeneity from subgroup correlation, describe causal forests and meta-learners at a high level, and identify sensitivity and falsification checks.

A treatment effect may differ across pre-treatment characteristics. CATE is a group-level conditional mean, not a guaranteed response for an individual. Searching many subgroups increases false discoveries, particularly when subgroup definitions are selected after seeing results.

Causal forests and meta-learners use machine learning to estimate heterogeneous effects. Their flexibility does not create causal identification. They still require a defensible study design, overlap, appropriate nuisance estimation, honest evaluation and uncertainty quantification.

### Sensitivity and falsification
A sensitivity analysis asks how conclusions change under plausible departures from assumptions. Examples include varying propensity clipping, bandwidths, matching calipers or model forms; reporting overlap exclusions and target-population changes; using credible negative-control outcomes or exposures; checking pre-treatment outcomes or pre-trends; and quantifying the strength an unmeasured confounder would need to change a conclusion.

A negative-control check is informative only when its causal relationships are understood. A failed placebo may reveal bias; a passed placebo does not prove validity.

### Guided practice
Pre-specify two subgroups that matter to a policy decision. State why they are substantively important, how you will handle uncertainty and what you will do if estimates are imprecise.

### Knowledge check
- Does CATE equal an individual treatment effect?
- What does a negative-control outcome test?
- Can a causal forest repair omitted confounders?

**Answer guidance:** No; it can probe specific bias pathways; no, the design assumptions remain necessary.

---

## Lesson 12: Communicating causal evidence and responsible use

### Learning objectives
Write a causal conclusion that separates estimate, uncertainty, assumptions, diagnostics and decision relevance.

A rigorous report starts with the question, not the estimator. Include population, intervention, comparator, outcome, follow-up, estimand, design, time zero, analysis population and identification assumptions. Report the estimate in interpretable units with uncertainty intervals and explain which units were lost due to overlap or missingness.

### A defensible reporting sequence
1. State the target trial or observational design.
2. Draw and explain the causal graph.
3. Name the estimand and target population.
4. Report treatment assignment and data quality.
5. Describe adjustment variables and why they are pre-treatment.
6. Report overlap, balance and influence of extreme weights.
7. Present the primary estimate and uncertainty.
8. Present sensitivity and falsification analyses.
9. Explain unmeasured confounding, transportability and implementation limits.
10. Translate the result into a decision statement that respects the evidence.

### Example conclusion
“In this synthetic illustration, the cross-fitted AIPW estimate is close to the known simulated ATE. The result demonstrates estimator behaviour under a data-generating process with measured confounding. It is not evidence that a real programme is effective. An applied evaluation would need a defined intervention, appropriate comparison design, credible covariate measurement, overlap, follow-up completeness and sensitivity analysis.”

### Ethics and safeguards
Causal recommendations can change who receives services. Analyse effects and harms, assess distributional consequences, document who is excluded by poor overlap, protect privacy, and involve relevant communities in defining meaningful outcomes. Do not infer that a policy is safe or fair from an average effect alone.

### Guided practice
Prepare a two-paragraph briefing for a programme director. The first paragraph must state the estimand, design, estimate and uncertainty. The second must identify the strongest assumption, one diagnostic and one limitation. Rewrite any sentence that implies the estimator itself proves causality.

### Knowledge check
1. What makes an estimated contrast causal rather than merely associational?
2. Why should an average effect not be the only input to a programme decision?
3. Which details must accompany an estimate so another analyst can reproduce it?

**Answer guidance:** A defensible design and credible identifying assumptions; distributional effects and potential harms matter; population, estimand, design, assumptions, data, specifications, diagnostics and uncertainty must be documented.

### Completion check
Can you state the estimand, draw a plausible DAG, explain why the chosen design identifies it, calculate an estimate, inspect diagnostics, discuss at least one failed assumption and communicate a cautious conclusion? If not, return to the relevant lesson before presenting a causal recommendation.
