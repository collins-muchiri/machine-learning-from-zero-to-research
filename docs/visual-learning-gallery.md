# Visual learning gallery

This gallery brings together teaching visuals from the published curriculum. Each chart uses illustrative or synthetic data. It is designed to build intuition before learners work through the full mathematical explanation, worked examples and notebook.


<section class="visual-learning-card" markdown>

## Module 09: Ensemble Learning

![Diagram comparing bagging, boosting and stacking, including independent fits, sequential corrections and out-of-fold meta-learning.](assets/learning/module-09-ensemble-methods.svg)

**What to notice:** Bagging fits learners independently and aggregates their predictions. Boosting fits learners sequentially to improve the current model. Stacking learns how to combine base-model predictions, using out-of-fold predictions to avoid leakage.

**Revision prompt:** Which ensemble approach would you test when one decision tree is unstable? What evidence would show that combining models genuinely helped?

[Open the module notes](module-09/index.md) · [Read the lessons](module-09/lessons.md) · [Run the ensemble capstone](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/27_ensemble_capstone.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 10: Advanced Statistical and Probabilistic Learning

![Conceptual flow from observed data through a probability model and posterior to a predictive distribution and calibrated decision.](assets/learning/module-10-probabilistic-learning.svg)

**What to notice:** Observations update a probability model. The posterior represents uncertainty about model parameters; the predictive distribution carries that uncertainty into future outcomes. Calibration and interval checks test whether uncertainty statements match observed results.

**Revision prompt:** How is a posterior distribution different from a posterior predictive distribution? What assumption supports split-conformal coverage?

[Open the module notes](module-10/index.md) · [Read the lessons](module-10/lessons.md) · [Run the calibration and conformal notebook](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/30_calibration_and_conformal.ipynb)

</section>


<section class="visual-learning-card" markdown>

## Module 11: Advanced Optimisation

![Learning pathway connecting conditioning, stochastic gradients, adaptive methods, schedules, proximal methods, second-order methods, constraints, Pareto analysis, hyperparameter search and reproducible experiments.](assets/learning/module-11/roadmap.svg)

**What to notice:** The sequence starts with the geometry and numerical behaviour of an optimisation problem, then introduces update rules, constraints, trade-offs and finally experimental evidence.

### Conditioning and gradient behaviour

![Well-conditioned and ill-conditioned quadratic contours.](assets/learning/module-11/conditioning.svg)

**What to notice:** A narrow valley has very different curvature in different directions. This can make gradient-based updates zigzag or progress slowly.

![Batch, stochastic and mini-batch gradient behaviour.](assets/learning/module-11/batch-methods.svg)

**What to notice:** Smaller batches can make gradient estimates noisier, while full batches provide a more stable average at a higher per-update data cost.

### Algorithms and schedules

![Momentum and adaptive optimiser comparison.](assets/learning/module-11/optimisers.svg)

**What to notice:** Momentum and adaptive methods use information from earlier gradients. The paths are illustrative and do not imply that one optimiser is universally best.

![Learning-rate schedules.](assets/learning/module-11/schedules.svg)

**What to notice:** Constant, step, exponential, cosine and warm-up schedules change the update size in different ways. The schedule unit and parameters must be reported.

### Proximal and constrained methods

![Coordinate descent movement.](assets/learning/module-11/coordinate-descent.svg)

**What to notice:** Coordinate descent updates one variable or block at a time while temporarily holding the others fixed.

![Soft-thresholding proximal operator.](assets/learning/module-11/soft-threshold.svg)

**What to notice:** Inputs inside the threshold interval map to zero; values outside it shrink towards zero.

![Newton and gradient-descent local models.](assets/learning/module-11/newton.svg)

**What to notice:** Newton's method uses curvature information through a local quadratic approximation.

![Constrained optimisation feasible region.](assets/learning/module-11/constraints.svg)

**What to notice:** A solution must satisfy all constraints as well as optimise the objective.

### Trade-offs and search

![Pareto frontier for prediction error and latency.](assets/learning/module-11/pareto.svg)

**What to notice:** Several candidates may be non-dominated. The final choice depends on operational requirements and constraints.

![Grid, random and Bayesian hyperparameter search.](assets/learning/module-11/hyperparameter-search.svg)

**What to notice:** Search methods use different strategies to explore a declared hyperparameter space. Keep the final test set out of the search.

**Revision prompt:** Explain why a lower objective value alone is not enough to declare an optimisation experiment successful.

[Open the Module 11 notes](module-11/index.md) · [Read the lessons](module-11/lessons.md) · [Run Notebook 31](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/31_first_order_stochastic_optimisation.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 12: Feature Engineering and Representation Learning

![Feature engineering pathway from raw observations to a monitored representation.](assets/learning/module-12/feature-engineering-pipeline.svg)

**What to notice:** The workflow starts with feature meaning and availability, then applies transformations fitted from training data. The final feature matrix is a contract shared by training and inference.

![Leakage-safe training and evaluation sequence.](assets/learning/module-12/leakage-safe-pipeline.svg)

**What to notice:** Splitting precedes fitting. Validation and test data use the fitted preprocessing rules but never influence imputation, scaling, vocabulary or feature selection.

![Illustrative reference and current feature distributions.](assets/learning/module-12/feature-drift.svg)

**What to notice:** The current distribution differs from the reference period under the same bins. This is a monitoring signal to investigate, not proof that predictive performance has degraded.

**Revision prompt:** Identify one learned transformation in the diagram. Explain which rows may be used to fit it and what must be persisted for inference.

[Open the Module 12 candidate notes](module-12/index.md) · [Read the lessons](module-12/lessons.md) · [Run Notebook 34](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/34_feature_types_missingness_and_encoding.ipynb)

</section>


<section class="visual-learning-card" markdown>

## Module 15: Computer Vision

![A computer-vision workflow from image acquisition and metadata through preprocessing, model representation, task-specific prediction, spatial evaluation and analyst review.](assets/learning/module-15-vision-workflow.svg)

**What to notice:** The workflow begins with source metadata and source-level splitting. Architecture is only one stage; spatial validation, task-specific metrics and human review determine whether the resulting evidence is defensible.

**Revision prompt:** Why should spatial blocks be assigned to partitions before extracting overlapping image patches?

[Open the module notes](module-15/index.md) · [Read the lessons](module-15/lessons-01-05.md) · [Run Notebook 45](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/45_vision_metrics_and_robustness.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 16: Sequence Models and Natural Language Processing

![A language-processing workflow from authorised source documents through text cleaning, tokenisation, sequence representation, model or retrieval, ranking and source-verified analyst review.](assets/learning/module-16-language-workflow.svg)

**What to notice:** Raw sources and metadata remain traceable after tokenisation and ranking. A high similarity score does not replace verification of source authority, date and passage context.

**Revision prompt:** What source fields should accompany a retrieved passage before an analyst can use it?

[Open the module notes](module-16/index.md) · [Read the lessons](module-16/lessons-01-05.md) · [Run Notebook 48](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/48_document_retrieval_capstone.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 17: Generative Modelling

![A governed dataset feeds autoregressive, variational autoencoder, adversarial, normalising flow and diffusion model families, followed by sample evaluation and provenance checks.](assets/learning/module-17-generative-workflow.svg)

**What to notice:** Model families use different objectives and sampling processes. Fidelity, diversity, coverage and memorisation are different evaluation questions, and none replaces data rights or human oversight.

**Revision prompt:** Which model family provides exact likelihood under an invertible transformation? Why is a realistic-looking sample not enough to demonstrate diversity or privacy?

[Open the module notes](module-17/index.md) · [Read the lessons](module-17/lessons-01-05.md) · [Run Notebook 51](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/51_diffusion_evaluation_and_provenance.ipynb)

</section>

## How to use the visuals

1. Read the title and caption first. Check whether the graphic uses illustrative or synthetic data.
2. Read both axes, units, labels and legend. Never interpret a chart from its shape alone.
3. Describe one pattern in plain language.
4. State one limitation or modelling assumption.
5. Open the linked lesson and notebook to reproduce the result or test a variation.

The diagrams in each module's lesson page show the reasoning sequence. The charts below provide a visual anchor for revision. Neither replaces the complete lesson notes, worked examples, exercises or assessment.

<section class="visual-learning-card" markdown>

## Module 00: Introduction to Machine Learning

![Two common prediction tasks: regression produces a numeric estimate, while classification produces a class.](assets/learning/module-00-task-types.svg)

**What to notice:** The target determines the task. A numerical count is a regression target; a category such as completed or not completed is a classification target.

**Revision prompt:** Could the same source table support two different prediction tasks? Define a different target for each.

[Open the module notes](module-00/index.md) · [Read the lessons](module-00/lessons.md) · [Work through examples](module-00/worked-examples.md)

</section>

<section class="visual-learning-card" markdown>

## Module 01: Python Programming for Machine Learning

![Illustrative counts of flagged quality issues and the subset with a review action recorded.](assets/learning/module-01-quality-checks.svg)

**What to notice:** Quality checks should be reported by rule. The actioned count is a subset of flagged issues, not a post-cleaning defect count. Missing values, duplicate identifiers and invalid values are different defects, and their counts may overlap.

**Revision prompt:** Which checks would you run before joining a requests table to a site register?

[Open the module notes](module-01/index.md) · [Read the lessons](module-01/lessons.md) · [Run the data-quality project](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/03_data_quality_project.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 02: Linear Algebra for Machine Learning

![A synthetic point cloud with its first principal component aligned to the direction of greatest variance.](assets/learning/module-02-pca-directions.svg)

**What to notice:** Principal components are directions in the transformed coordinate system. The first component captures the largest variance direction in this example; that does not make it a causal explanation.

**Revision prompt:** What information might be lost when observations are projected onto fewer components?

[Open the module notes](module-02/index.md) · [Read the lessons](module-02/lessons.md) · [Run the PCA project](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/06_regression_and_pca_project.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 03: Calculus and Optimisation Foundations

![A quadratic loss curve showing gradient descent steps toward a lower-loss region.](assets/learning/module-03-gradient-descent.svg)

**What to notice:** The gradient gives the local direction of steepest increase. Gradient descent subtracts a learning-rate-scaled gradient to move toward lower loss.

**Revision prompt:** What could happen if the learning rate is too large or too small?

[Open the module notes](module-03/index.md) · [Read the lessons](module-03/lessons.md) · [Run the gradient descent project](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/09_gradient_descent_linear_regression.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 04: Probability and Statistics

![Binomial probability mass function for ten trials with a success probability of 0.30.](assets/learning/module-04-binomial-distribution.svg)

**What to notice:** The most likely count is not the only possible count. The distribution represents uncertainty across a set of outcomes; the expected count is three.

**Revision prompt:** How would the distribution change if the number of trials increased while the success probability stayed the same?

[Open the module notes](module-04/index.md) · [Read the lessons](module-04/lessons.md) · [Run the probability notebooks](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/tree/main/notebooks)

</section>

<section class="visual-learning-card" markdown>

## Module 05: Data Science and Scientific Computing

![Illustrative counts of rows flagged by four data-quality rules in a synthetic dataset.](assets/learning/module-05-quality-profile.svg)

**What to notice:** A record may fail more than one rule. Do not add issue counts and call the result a unique number of defective rows unless overlap has been checked.

**Revision prompt:** What denominator, definition and overlap note should accompany a data-quality percentage?

[Open the module notes](module-05/index.md) · [Read the lessons](module-05/lessons.md) · [Run the reproducible pipeline](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/15_reproducible_scientific_data_pipeline.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 06: Supervised Learning

![Two illustrative classes separated by a linear decision boundary.](assets/learning/module-06-classification-boundary.svg)

**What to notice:** A classifier divides feature space into predicted regions. A visually clean boundary on training examples is not proof of generalisation.

**Revision prompt:** What happens to false positives and false negatives when the decision threshold changes?

[Open the module notes](module-06/index.md) · [Read the lessons](module-06/lessons.md) · [Run the supervised learning capstone](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/18_supervised_learning_capstone.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 07: Model Evaluation and Validation

![Calibration diagram comparing an illustrative reliability curve to the ideal diagonal.](assets/learning/module-07-calibration-curve.svg)

**What to notice:** Calibration compares predicted probabilities with observed event frequencies. A model can rank cases reasonably well and still produce probabilities that are systematically too high or too low.

**Revision prompt:** Why is a calibrated probability useful when decisions depend on risk or expected cost?

[Open the module notes](module-07/index.md) · [Read the lessons](module-07/lessons.md) · [Run the calibration notebook](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/20_metrics_and_calibration.ipynb)

</section>

<section class="visual-learning-card" markdown>

## Module 08: Unsupervised Learning

![Three illustrative clusters with isolated observations that may be treated as noise.](assets/learning/module-08-cluster-structure.svg)

**What to notice:** Discovered groups depend on the selected features, distance measure, scaling and algorithm. Isolated observations are not automatically data errors.

**Revision prompt:** How could the same observations be grouped differently by K-means and DBSCAN?

[Open the module notes](module-08/index.md) · [Read the lessons](module-08/lessons.md) · [Run the clustering notebook](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/22_clustering_methods.ipynb)

## A final revision routine

For every module, finish with a four-line note:

- **Concept:** Explain the central idea without copying the definition.
- **Evidence:** Record the example, calculation or plot that supports your understanding.
- **Assumption:** Name one assumption or condition that could change the result.
- **Next action:** Identify the next lesson, notebook or exercise that will close your biggest knowledge gap.

Continue from [Module 00](module-00/index.md) in order, or use the [learning pathways](learning-pathways.md) to revisit prerequisites before advancing.

</section>

