# Module 12: Feature Engineering and Representation Learning

> **Teaching status:** In review. This teaching package is on a feature branch and is not yet part of the published course. Its status will change only after tests, notebook execution, strict documentation build, responsive checks, review, merge and Pages deployment succeed.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 2: Classical machine learning |
| Prerequisites | Modules 02–11, especially data preparation, model evaluation, probabilistic learning and optimisation |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 10 |
| Practical notebooks | 3, numbered 34–36 |
| Main tools | Python, pandas, NumPy, scikit-learn, Matplotlib |
| Practical lab | Leakage-safe preprocessing and modelling pipeline |
| Capstone | Reproducible feature engineering and representation review |

## Why this module matters

A model does not learn directly from a business question. It learns from the representation supplied to it: columns, values, categories, text vectors, dates, lags and other derived inputs. A well-designed representation can make useful patterns easier to learn. A careless representation can hide meaning, amplify noise, encode an unfair proxy or leak information that would not exist when a prediction is made.

Feature engineering is the disciplined process of converting raw observations into useful model inputs. Representation learning allows an algorithm to construct a compact or task-specific representation from data. Both require domain reasoning, validation, reproducibility and a clear account of what information was available at prediction time.

This module continues from the optimisation work in Module 11. It shifts the question from *how should a model fit its parameters?* to *what information should the model receive, and how can that representation be built and monitored safely?*

## Learning outcomes

By the end of this module, learners should be able to:

1. Distinguish numeric, categorical, ordinal, binary, datetime, text, identifier and target fields.
2. Propose domain-informed features and document their meaning, units, availability and limitations.
3. investigate missingness and choose defensible imputation and categorical-encoding strategies.
4. Explain and apply scaling, transformations, discretisation, interactions and polynomial features.
5. Compare filter, wrapper and embedded feature-selection methods, including regularisation.
6. Construct text statistics, TF-IDF representations, calendar fields, lags and rolling summaries.
7. Build a heterogeneous preprocessing and modelling pipeline that learns transformations from training data only.
8. Explain embeddings and dimensionality reduction, and evaluate representations without treating an embedding as ground truth.
9. Monitor feature missingness and distribution changes, and distinguish drift signals from evidence of model failure.
10. Record feature definitions, source snapshots, fitting cutoffs and code revisions in a reproducible manifest.

## Prerequisite readiness

Learners should be able to read a pandas DataFrame, distinguish a training set from a test set, fit a scikit-learn estimator, interpret basic classification or regression metrics, and explain why preprocessing can leak information.

Revisit Module 05 for cleaning and provenance, Module 06 for supervised learning, Module 07 for validation, Module 09 for ensembles, Module 10 for uncertainty and Module 11 for optimisation.

## Learning pathway

![Feature engineering pathway from raw data to monitored representation](../assets/learning/module-12/feature-engineering-pipeline.svg)

1. Feature types and domain-informed design.
2. Missing values and categorical encoding.
3. Scaling, transformations and discretisation.
4. Interaction and polynomial features.
5. Feature selection and regularisation.
6. Text and time-series feature construction.
7. Leakage-safe preprocessing pipelines.
8. Embeddings and learned representations.
9. Representation evaluation and drift.
10. Feature stores and reproducibility concepts.

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [34: Feature types, missingness and encoding](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/34_feature_types_missingness_and_encoding.ipynb) | Schema review, rare categories, missingness, text statistics and date features | 1–2, 6 |
| [35: Transformations, interactions and temporal features](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/35_transformations_interactions_and_temporal_features.ipynb) | Scaling, polynomial expansion, selection and causal lags | 3–6 |
| [36: Pipelines, embeddings, drift and manifests](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/36_pipelines_embeddings_drift_and_manifests.ipynb) | Training-only preprocessing, text embeddings, drift and reproducibility | 7–10 |

All notebook data are synthetic and generated with fixed random seeds. No private records or network downloads are required.

## Reusable Python package

The `src/module12/` package provides:

- `FeatureSchema` and `infer_feature_schema` for explicit feature contracts.
- Scikit-learn-compatible rare-category, datetime and text-statistic transformers.
- `build_lag_features` for grouped, time-ordered lag and rolling features that exclude the current row.
- `make_preprocessor`, `make_model_pipeline` and `make_text_embedding_pipeline`.
- `CorrelationFilter`, `population_stability_index` and `feature_drift_report`.
- `FeatureDefinition` and `FeatureManifest` for a serialisable reproducibility record.

These utilities are teaching components. They do not provide a hosted feature store, online serving database, model registry or monitoring service.

## Assessment overview

| Component | Weight |
|---|---:|
| Feature-type reasoning and domain review | 10% |
| Missingness and categorical-encoding exercises | 10% |
| Scaling, transformation and interaction lab | 10% |
| Feature-selection analysis | 10% |
| Text and time-series feature lab | 10% |
| Leakage-safe pipeline and representation evaluation | 20% |
| Reproducible capstone | 25% |
| Technical communication and reflection | 5% |
| **Total** | **100%** |

See [Assessment and marking rubric](assessment.md).

## Module resources

- [Ten lesson guides](lessons.md)
- [Worked examples](worked-examples.md)
- [Exercises and solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment](assessment.md)
- [Capstone project](project.md)
- [References and source map](references.md)

## How to study

For each feature, write down its definition, source, unit, valid time, missing-value meaning and intended modelling role before writing code. Split data before fitting transformations. Run the matching notebook from a clean kernel. Inspect the transformed feature names and shapes, then explain what each output represents. Keep the untouched source columns and document the steps that produced each derived column.

## Completion criteria

Complete all ten lessons, attempt the exercises, execute all three notebooks from clean kernels, pass the knowledge checks and submit a capstone with a fitted preprocessing pipeline, point-in-time-safe features, evaluation evidence, drift report and feature manifest.

The module may be labelled published only after the teaching standard, automated tests, notebook execution, strict documentation build, responsive checks, review and deployment pass.

See the [module development standard](../module-development-standard.md), [academic verification standard](../research/ACADEMIC_VERIFICATION_STANDARD.md) and [instructional quality audit](../research/INSTRUCTIONAL_QUALITY_AUDIT.md).

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 11: Advanced Optimisation](../module-11/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 13: Causal Machine Learning](../curriculum/classical-ml.md#module-13-causal-machine-learning)

</div>

</div>
