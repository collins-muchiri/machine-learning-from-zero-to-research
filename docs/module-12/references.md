# Module 12 references and source map

The following sources support the terminology, algorithms and software interfaces used in this module. Consult the cited sections for the exact assumptions of a method or library version.

## Feature engineering and selection

1. Kuhn, M. and Johnson, K. (2019). *Feature Engineering and Selection: A Practical Approach for Predictive Models*. CRC Press. [Publisher page](https://www.routledge.com/Feature-Engineering-and-Selection-A-Practical-Approach-for-Predictive-Models/Kuhn-Johnson/p/book/9781138079229). Supports feature construction, filtering, wrapper and embedded selection, resampling and practical modelling workflows.
2. Kuhn, M. and Johnson, K. (2013). *Applied Predictive Modeling*. Springer. [Book page](https://link.springer.com/book/10.1007/978-1-4614-6849-3). Supports preprocessing, predictor screening, resampling and model evaluation.
3. Géron, A. (2022). *Hands-On Machine Learning with Scikit-Learn, Keras, and TensorFlow*, 3rd edition. O'Reilly Media. [Publisher page](https://www.oreilly.com/library/view/hands-on-machine-learning/9781098125967/). Supports preprocessing, pipelines, feature extraction and representation learning.

## Official scikit-learn documentation

4. [Common pitfalls and recommended practices](https://scikit-learn.org/stable/common_pitfalls.html). Use for inconsistent preprocessing, data leakage and training-only fitting.
5. [Pipelines and composite estimators](https://scikit-learn.org/stable/modules/compose.html). Use for Pipeline and ColumnTransformer design.
6. [Preprocessing data](https://scikit-learn.org/stable/modules/preprocessing.html). Use for scaling, encoding, imputation and discretisation.
7. [Feature extraction](https://scikit-learn.org/stable/modules/feature_extraction.html). Use for text vectorisation and feature construction.
8. [Feature selection](https://scikit-learn.org/stable/modules/feature_selection.html). Use for filter, wrapper and embedded selection.
9. [TruncatedSVD API](https://scikit-learn.org/stable/modules/generated/sklearn.decomposition.TruncatedSVD.html). Use for low-rank representations of sparse document-feature matrices.
10. [TfidfVectorizer API](https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html). Use for vocabulary, tokenisation, weighting and vector normalisation options.

## Time-series validation and leakage

11. scikit-learn. [Time-related feature engineering](https://scikit-learn.org/stable/auto_examples/applications/plot_time_series_lagged_features.html). Use for lagged features, chronological evaluation and the effect of random splitting on time-dependent tasks.
12. scikit-learn. [TimeSeriesSplit API](https://scikit-learn.org/stable/modules/generated/sklearn.model_selection.TimeSeriesSplit.html). Use for expanding-window time-based cross-validation and gap configuration.

## Drift and feature-store concepts

13. Sculley, D. et al. (2015). *Hidden Technical Debt in Machine Learning Systems*. Advances in Neural Information Processing Systems. [Paper](https://papers.nips.cc/paper_files/paper/2015/hash/86df7dcfd896fcaf2674f757a2463eba-Abstract.html). Supports the discussion of data dependencies, feedback loops, configuration and operational debt.
14. [Feast documentation](https://docs.feast.dev/). Use as an example of offline/online feature-store concepts, feature definitions and retrieval. This course does not implement a Feast deployment.
15. [Evidently documentation](https://docs.evidentlyai.com/). Use as an example of data and model monitoring reports. The Module 12 PSI utilities are intentionally much smaller and should not be confused with a full monitoring platform.

## Lesson-to-source map

| Lesson | Main supporting sources |
|---|---|
| 1. Feature types and domain-informed design | Kuhn & Johnson (2019); Géron (2022) |
| 2. Missing values and categorical encoding | Kuhn & Johnson (2019); scikit-learn preprocessing |
| 3. Scaling, transformations and discretisation | scikit-learn preprocessing; Géron (2022) |
| 4. Interaction and polynomial features | Kuhn & Johnson (2019); scikit-learn preprocessing |
| 5. Feature selection and regularisation | scikit-learn feature selection; Kuhn & Johnson (2019) |
| 6. Text and time-series feature construction | scikit-learn feature extraction and time-series example |
| 7. Leakage-safe preprocessing pipelines | scikit-learn common pitfalls and composite estimators |
| 8. Embeddings and learned representations | Géron (2022); TruncatedSVD and TfidfVectorizer API |
| 9. Representation evaluation and drift | scikit-learn common pitfalls; Sculley et al. (2015); Evidently |
| 10. Feature stores and reproducibility concepts | Feast; Sculley et al. (2015) |

## Interpretation notes

- A high predictive score does not establish that a feature is causal or appropriate.
- A feature-store manifest identifies a feature contract but does not preserve the source data, code, fitted transformer or runtime environment by itself.
- PSI is a descriptive distribution comparison. Threshold interpretation depends on binning, sample size and operational context.
- The scikit-learn documentation is versioned. Check the API documentation corresponding to the environment lock used to execute the course notebooks.
