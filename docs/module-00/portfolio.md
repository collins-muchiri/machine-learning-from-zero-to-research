# Portfolio assignment: ML problem-framing dossier

## Brief

Prepare a decision-ready dossier for a realistic problem where machine learning might help. Use the essential-supply case study or choose another non-sensitive problem for which synthetic or public, licensed data can be used. The goal is to justify the task and evaluation design, not to train the most complex algorithm.

## Required deliverables

1. **Problem statement:** decision, current process, intended users, affected people and why improvement matters.
2. **Task specification:** unit of analysis, inputs, target, prediction time, task type and intended use.
3. **Data dictionary:** at least six fields with definitions, sources, units, missing-value meaning and prediction-time availability.
4. **Data risk assessment:** provenance, coverage, label quality, leakage risks, privacy and retention.
5. **Baseline and evaluation plan:** at least one simple baseline, metric definitions, split design and rationale.
6. **Responsible-ML register:** at least four risks, affected stakeholders, safeguards, owners and review triggers.
7. **Python evidence:** run Notebook 00 or 01 and include outputs or a reproducibility note.
8. **Recommendation:** proceed, run a limited pilot, gather better data, use a non-ML approach or stop.

## Suggested submission layout

~~~text
portfolio-module-00/
├── README.md
├── problem-statement.md
├── task-specification.md
├── data-dictionary.csv
├── risk-register.md
├── evaluation-plan.md
├── notebooks/
│   └── module00-practical.ipynb
└── decision-note.md
~~~

Do not commit personal, health, financial or confidential organisational records. Use synthetic data, public data with a clear licence, or safely aggregated data. Document provenance and licence.

## Assessment weighting

| Dimension | Weight |
|---|---:|
| Problem and decision framing | 15% |
| Task specification and prediction-time reasoning | 15% |
| Data dictionary and leakage analysis | 15% |
| Baseline and evaluation plan | 20% |
| Responsible-ML register | 15% |
| Reproducibility and Python evidence | 10% |
| Recommendation and limitations | 10% |

## Peer review

Exchange dossiers with a peer. Identify one hidden assumption, one unavailable or risky feature, one weakness in the baseline, one likely failure mode and one improvement. The author responds by explaining which feedback was accepted or rejected and why.

**Completion standard:** another practitioner should understand the intended decision, reproduce the evaluation plan and identify conditions under which the system should not be used.
