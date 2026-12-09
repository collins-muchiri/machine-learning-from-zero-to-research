# Case study: Evaluating an additional service-support offer

## Scenario

A fictional public service is considering offering one additional case-management appointment to eligible applicants. Managers want to know whether an offer increases completion within 90 days and whether the effect differs by baseline need. The exercise uses synthetic records only. It does not evaluate a real agency, service or population.

## Decision and estimand

The primary question is the average effect of being offered the appointment, compared with not being offered it, among applicants eligible at a clearly defined baseline date. The primary outcome is a binary indicator of completing the defined service within 90 days. The intention-to-treat effect of the offer is preferred for the operational decision because the organisation controls the offer, not whether each person attends.

## Data dictionary

| Field | Meaning | Timing and role |
|---|---|---|
| unit_id | Synthetic unique identifier | Baseline identifier, not a causal predictor by itself |
| baseline_need | Pre-offer need score | Candidate confounder |
| prior_access | Prior service access indicator | Pre-offer covariate |
| offer | Whether an additional session was offered | Treatment |
| attended | Whether the applicant attended | Post-treatment mediator/adherence |
| completed_90d | Completion within 90 days | Outcome |
| contactable_90d | Whether outcome could be observed | Follow-up/selection indicator |

## Causal diagram

~~~mermaid
flowchart LR
  N[Baseline need] --> O[Offer]
  N --> Y[Completion]
  P[Prior access] --> O
  P --> Y
  O --> A[Attendance]
  A --> Y
  U[Motivation, partly unmeasured] --> A
  U --> Y
  O --> C[Contactable]
  Y --> C
~~~

For the total effect of the offer, adjust for justified pre-offer common causes such as baseline need and prior access. Do not adjust automatically for attendance, which is post-offer. Conditioning on contactability may induce selection if both offer and completion affect observation.

## Study-design investigation

1. Determine whether an actual random allocation rule was used.
2. If randomised, estimate the ITT effect by offer assignment and report take-up, contamination and missing outcomes.
3. If observational, define a target trial first. Inspect assignment processes and identify plausible common causes.
4. Estimate propensity scores from pre-offer covariates only. Plot overlap and inspect extreme weights.
5. Report covariate balance before and after weighting.
6. Compare outcome regression, IPW and cross-fitted AIPW as sensitivity to nuisance-model choices, not as substitutes for identification.
7. If data contain repeated periods and a policy rollout, consider DiD only after investigating parallel trends, timing, spillovers and composition.
8. State which assumptions cannot be tested from the observed data.

## Expected deliverables

- A two-page target-trial protocol.
- A DAG with explanation for every adjustment decision.
- A table showing baseline characteristics by treatment status.
- Overlap plots, weight tails, effective sample size and balance diagnostics.
- At least two estimators with uncertainty intervals in a complete analysis.
- Sensitivity and missing-data discussion.
- A decision brief explaining what the evidence supports and what remains unknown.

## Discussion prompts

Could a person decline an offer for reasons related to their expected outcome? Does attendance answer the decision-maker's question, or should the intervention be the offer? How might missing 90-day outcomes differ by treatment? Which group could be harmed by an implementation change even if the average effect is positive?

## Responsible-use constraints

Do not use real case-management, beneficiary or client records in a public repository. Any real evaluation requires lawful access, data minimisation, appropriate governance, safeguards for sensitive data, and meaningful engagement with affected stakeholders. Report harms and distributional outcomes, not only the average benefit.
