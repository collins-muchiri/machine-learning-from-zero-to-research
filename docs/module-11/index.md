# Module 11: Advanced Optimisation

> **Teaching status:** In development. This page is the module learning entry point; status changes only after the release gates pass.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 2: Classical machine learning |
| Prerequisites | Modules 02–10, especially Modules 03, 06, 07 and 10 |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 10 |
| Practical notebooks | 3, numbered 31–33 |
| Main tools | Python, NumPy, SciPy, pandas, Matplotlib and scikit-learn |
| Capstone | Optimisation Benchmarking and Model-Training Decision System |

## Why this module matters

A machine learning model has parameters that determine its predictions. Training tries to find parameter values that make a chosen objective, such as prediction loss, sufficiently small. Optimisation studies how to find good values efficiently and reliably.

Earlier modules introduced derivatives, gradients, loss functions, supervised learning, model evaluation and probabilistic learning. This module asks how to choose an optimisation method, diagnose slow or unstable progress, handle constraints and compare solutions when no single objective tells the whole story.

## Learning outcomes

By the end of the module, learners should be able to:

1. Formulate an optimisation problem by identifying decision variables, an objective and constraints.
2. Explain numerical conditioning, floating-point limitations and scaling.
3. Implement and compare batch, stochastic and mini-batch gradient methods.
4. Explain momentum and adaptive first-order optimisers without treating them as universally superior.
5. Calculate and interpret common learning-rate schedules.
6. Apply coordinate descent and proximal methods to appropriate objectives.
7. Explain Newton and quasi-Newton steps using a local quadratic approximation.
8. Formulate constrained and regularised optimisation problems and check feasibility.
9. Compare solutions using Pareto dominance and trade-off analysis.
10. Design leakage-safe hyperparameter searches.
11. Diagnose optimisation using objective values, gradient norms, constraint violations and computational cost.
12. Produce a reproducible experiment and defend an algorithm-selection decision.

## Prerequisite readiness

Learners should be able to differentiate a simple function, calculate a gradient for a small multivariable function, explain a loss function, use NumPy arrays, fit a simple regression model, distinguish training/validation/test data, and interpret a standard deviation.

Revisit Module 02 for vectors and matrices, Module 03 for gradients and Hessians, Module 06 for loss functions, Module 07 for leakage-safe evaluation and Module 10 for uncertainty.

## Learning pathway

1. Numerical conditioning and stability.
2. Batch, stochastic and mini-batch gradient descent.
3. Momentum and adaptive optimisers.
4. Learning-rate schedules and warm-up.
5. Coordinate descent and proximal methods.
6. Second-order optimisation.
7. Constrained and regularised optimisation.
8. Multi-objective optimisation.
9. Hyperparameter optimisation.
10. Reproducible optimisation experiments.

![Module 11 learning pathway](../assets/learning/module-11/roadmap.svg)

## Assessment overview

| Component | Weight |
|---|---:|
| Mathematical concepts and derivations | 15% |
| First-order and stochastic optimisation lab | 15% |
| Momentum, adaptive methods and schedules | 10% |
| Proximal, second-order and constrained methods | 15% |
| Multi-objective and hyperparameter experiments | 10% |
| Reproducible capstone | 30% |
| Technical communication and reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%. See [Assessment](assessment.md).

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [31: First-order and stochastic optimisation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/feat/module-11-advanced-optimisation/notebooks/31_first_order_stochastic_optimisation.ipynb) | Conditioning, batch sizes, momentum and schedules | 1–4 |
| [32: Proximal, second-order and constrained optimisation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/feat/module-11-advanced-optimisation/notebooks/32_proximal_second_order_constrained.ipynb) | Proximal methods, Newton methods and constraints | 5–7 |
| [33: Multi-objective and hyperparameter experiments](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/feat/module-11-advanced-optimisation/notebooks/33_multiobjective_hyperparameter_experiments.ipynb) | Pareto analysis, search and reproducibility | 8–10 |

## Module resources

- [Ten complete lesson guides](lessons.md)
- [Worked examples](worked-examples.md)
- [Exercises and solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and marking rubric](assessment.md)
- [Capstone project](project.md)
- [References and source map](references.md)
- [Dataset provenance register](../research/DATASET_PROVENANCE_REGISTER.csv)
- [Visual asset licence register](../research/VISUAL_ASSET_LICENCE_REGISTER.csv)

## How to study

Read the intuition before the equation. Work each numerical example by hand, then run the matching notebook. Before viewing a solution, write down what you expect and why. Interpret every chart in words. Keep an experiment log containing the objective, starting point, algorithm, settings, stopping rule, result and limitations.

## Completion criteria

Complete all lessons, attempt the exercises and knowledge checks, run all three notebooks from clean kernels, and submit a capstone that meets its acceptance criteria. The module may be labelled published only after the full module development and release standards pass.

See the [module development standard](../module-development-standard.md), [academic verification standard](../research/ACADEMIC_VERIFICATION_STANDARD.md) and [instructional quality audit](../research/INSTRUCTIONAL_QUALITY_AUDIT.md).


## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">PREVIOUS MODULE</span>

[Module 10: Advanced Statistical and Probabilistic Learning](../module-10/index.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 12: Feature Engineering and Representation Learning](../curriculum/classical-ml.md#module-12-feature-engineering-and-representation-learning)

</div>

</div>
