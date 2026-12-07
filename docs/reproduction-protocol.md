# Research reproduction protocol

Use this protocol whenever a learner reproduces a published result, compares an implementation with a paper, or reports a new experiment. It is designed to make the work inspectable by another learner using the same permitted data and a compatible environment.

## 1. Define the target

Before coding, record:

- Research question and the exact claim or result being examined.
- Hypothesis and expected direction or numerical range.
- Primary outcome metric and how it is calculated.
- Dataset, population, task and evaluation split used by the source.
- What counts as a successful reproduction and which differences would matter.

Separate the source author's reported result from your own expected result. Do not change the success criterion after seeing the test results.

## 2. Freeze the inputs

Create a run manifest containing:

| Field | Required record |
|---|---|
| Source | Paper title, authors, year, DOI or stable URL, version and relevant page/table/figure |
| Code | Repository URL, release or commit SHA, local modifications |
| Data | Provider, dataset identifier, version, retrieval date, licence and checksum |
| Environment | Python version, operating system, package versions and hardware |
| Randomness | Seeds, deterministic settings and any known nondeterminism |
| Split | Train, validation and test definitions, grouping or time-order rules |
| Configuration | Model, hyperparameters, preprocessing and stopping criteria |

Do not store credentials or restricted data in the manifest. Keep large datasets outside Git and document how to obtain them lawfully.

## 3. Rebuild the method

Implement the method described by the source, not merely a model with a similar name. Record differences in preprocessing, feature construction, optimisation, architecture, initialisation, data filtering and evaluation.

Start with a simple baseline. Then run the target method under the same data and evaluation conditions. When the paper omits a detail, state the assumption and run a sensitivity check where it could change the conclusion.

## 4. Evaluate with appropriate evidence

Report the metric definition, unit, aggregation method and sample size. Where relevant, include uncertainty intervals, repeated-seed variability, calibration, subgroup performance, error analysis and computational cost.

Check for data leakage, duplicate observations across splits, post-outcome features, temporal leakage and test-set reuse. Do not select hyperparameters or decision thresholds on the final test set.

A matching headline score alone is not proof of reproduction. Compare intermediate outputs, expected qualitative behaviour and relevant tables or figures from the source.

## 5. Record deviations and results

Use a result table with one row per run:

| Run ID | Commit | Data version | Configuration | Seed | Metric | Uncertainty | Runtime | Notes |
|---|---|---|---|---|---|---|---|---|

Explain every material deviation from the source. Classify the result as reproduced, partially reproduced, not reproduced or inconclusive, and justify the classification with evidence.

## 6. Minimum deliverables

A portfolio-quality reproduction should contain:

1. A short question and methods summary.
2. A complete source and dataset attribution record.
3. An environment file or dependency lock and a run manifest.
4. Executable code or notebooks with assertions for key results.
5. Baseline and target-method results with uncertainty and limitations.
6. A comparison with the source result and an explanation of deviations.
7. A concise report that another learner can follow.

Use the [source citation and attribution standard](source-attribution.md) for references and provenance. The course's [ML Research and Engineering Laboratory](projects/ml-research-engineering-lab/README.md) provides the wider project context.
