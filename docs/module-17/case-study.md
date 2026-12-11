# Module 17 applied case study: Synthetic data for a service-demand simulation

## Scenario

A public-service planning team needs synthetic weekly service-demand sequences to test dashboard load, staffing scenarios and data-pipeline behaviour. The real operational dataset is incomplete, contains confidential operational fields and has not been approved for generative-model training. The team can begin with a fully synthetic dataset generated from published assumptions.

The case study asks whether a simple generative model can reproduce declared statistical patterns without exposing private records or implying that synthetic observations are real demand.

## Data and governance boundary

The supplied teaching examples use synthetic values generated in code. Do not upload beneficiary lists, staff schedules, addresses, contact details, case notes or unapproved service records. If an organisation later considers real training data, its data owner must approve the purpose, legal basis, licence, access, retention and model-release conditions.

## Data dictionary

| Field | Type | Meaning | Teaching rule |
|---|---|---|---|
| week_index | Integer | Ordered week number | Synthetic sequence index |
| demand_count | Non-negative integer | Simulated weekly service volume | Generated from declared distribution assumptions |
| service_type | Category | Synthetic service group | No real client or case category |
| scenario_id | String | Synthetic scenario identifier | Stable split/group key |
| split | Category | Train, validation or test | Assigned before model fitting |

## Investigation questions

1. Does the candidate model reproduce the mean and spread of the synthetic training distribution?
2. Does it cover both components of a deliberately multimodal toy distribution?
3. Does an autoregressive baseline preserve short-range sequence patterns?
4. How sensitive are results to random seed, sample count, schedule or sampling parameter?
5. Does the model reproduce implausible sequences or fail under an out-of-distribution scenario?
6. What provenance and release evidence would be required before any real-data experiment?

## Experimental protocol

1. Define the simulation use case and the consequences of unrealistic synthetic data.
2. Generate the teaching dataset from explicit parameters and record the seed.
3. Split by scenario or sequence group before fitting, so related windows do not cross partitions.
4. Establish a simple baseline, such as independent sampling from the training marginal or a categorical context-count model.
5. Fit or calculate one candidate generative component using training data only.
6. Compare sample distributions using declared metrics and visual inspection.
7. Review sequence plausibility, diversity, tails and coverage across repeated seeds.
8. Record limitations and refuse operational use until a separate governance and validation process is completed.

## Required deliverables

- A data manifest with generation code, assumptions, seed, field definitions and split strategy.
- A baseline and candidate-model description, including objective and sampling procedure.
- Executed notebooks with fixed configurations.
- Metric table with sample size, feature space, bandwidth or projection count, and random seeds.
- At least five failure examples or failure categories.
- A provenance, privacy, memorisation and release-risk assessment.
- A short recommendation that distinguishes simulation testing from operational forecasting.

## Responsible use

Synthetic data can still encode assumptions, amplify bias or reveal information when derived from real examples. In this case, the first version must be generated from transparent mathematical rules, not from confidential source records. Any later use of real data requires prior approval and a documented assessment of re-identification, memorisation, consent, intellectual-property, security and downstream misuse risks.

Generated sequences must be labelled as synthetic. They must not be entered into official reporting systems, treated as observed service demand, used to allocate services or represented as evidence about actual communities. A human owner must review the intended use and have authority to stop it.

## Discussion

Would you choose an autoregressive model, VAE, GAN, flow or diffusion model for the stated simulation? The correct answer depends on the output type, required likelihood, data volume, compute, diversity, ease of validation and failure consequences. Defend the choice against a simpler baseline rather than choosing the newest architecture.
