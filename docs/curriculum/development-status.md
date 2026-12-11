# Curriculum development status

The programme roadmap contains 29 modules. This page distinguishes material learners can study now from module outlines that still need to be developed into complete teaching experiences.

## Current release

**Published teaching packages:** Modules 00–17 have dedicated teaching pages, practical notebooks, assessments and applied work. The current published release contains 195 sequenced lessons and 53 executable course notebooks. Module 03 includes expanded beginner-first explanations of mathematical function families. Module 10 adds likelihood estimation, Bayesian updating, predictive uncertainty, calibration and conformal prediction. Module 11 adds numerical stability, stochastic and adaptive optimisation, proximal and constrained methods, Pareto analysis and reproducible hyperparameter experiments. Module 12 adds leakage-safe feature schemas, transformations, temporal features, embeddings, drift diagnostics and feature manifests. Module 13 teaches causal inference and defensible treatment-effect estimation. Module 14 introduces neural network mathematics and a tested NumPy implementation.

**Module 11 release:** Published through [pull request #19](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/19), merged on 9 December 2026. The package includes ten lesson guides, worked examples, exercises and solutions, a case study, assessment, capstone, references, three notebooks, reusable Python utilities, regression tests and original SVG learning diagrams.

**Module 12 release:** Merged to main through [pull request #21](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/21). The merge added ten lesson guides, worked examples, exercises and solutions, a case study, assessment, capstone, references, three notebooks, reusable Python utilities and regression tests.

**Module 13 release:** Published through [pull request #22](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/22), merged on 10 December 2026. The package contains twelve lessons, worked examples, exercises and solutions, a synthetic programme-evaluation case study, assessment, capstone, references, three notebooks, causal estimators and diagnostic utilities with tests.

**Module 14 release:** Published through [pull request #22](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/22), merged on 10 December 2026. The package contains ten lessons, worked examples, exercises and solutions, a synthetic XOR case study, assessment, capstone, references, three notebooks, a NumPy MLP with gradient inspection and tests. PyTorch is an optional local learning path, not a default CI dependency.

**Roadmap outlines only:** Modules 18–28 remain curriculum outlines. Their topic lists are planning material, not completed lessons, labs or assessments.

## Module-by-module status

| Module | Topic | Status | Current evidence or next development requirement |
|---:|---|---|---|
| 00 | Introduction to Machine Learning | Teaching package published | Eight lessons, worked examples, quiz and answer key, case study, portfolio assignment and introductory notebooks |
| 01 | Python Programming for Machine Learning | Teaching package published | Eleven lessons, three notebooks, worked examples, exercises and solutions, case study, assessment and tested data-quality project |
| 02 | Linear Algebra for Machine Learning | Teaching package published | Ten lessons, three notebooks, worked examples, exercise solutions, assessment, case study and NumPy project |
| 03 | Calculus and Optimisation Foundations | Teaching package published | Ten lessons, three notebooks, worked derivations, beginner-first function-family explanations, exercise solutions, assessment and tested gradient-descent project |
| 04 | Probability and Statistics | Teaching package published | Twelve lessons, worked examples, exercises and solutions, three notebooks, case study, Bayesian capstone, assessment and tested utilities |
| 05 | Data Science and Scientific Computing | Teaching package published | Twelve lessons, three notebooks, synthetic data, worked examples, exercises and solutions, tested data pipeline, case study and capstone |
| 06 | Supervised Learning | Teaching package published | Twelve lessons, three notebooks, synthetic regression and classification datasets, tested model utilities, examples, exercises, assessment and capstone |
| 07 | Model Evaluation and Validation | Teaching package published | Twelve lessons, three executable notebooks, synthetic grouped/time-indexed datasets, split diagnostics, metrics, calibration, bootstrap and subgroup utilities, assessment and capstone |
| 08 | Unsupervised Learning | Teaching package published | Twelve lessons, three executable notebooks, synthetic service-profile and two-moons datasets, clustering/metric/stability utilities, anomaly detectors, assessment and responsible discovery capstone |
| 09 | Ensemble Learning | Teaching package published | Twelve lessons, three executable notebooks, tested bagging/forest/boosting/stacking utilities, permutation importance, diversity analysis, assessment and capstone |
| 10 | Advanced Statistical and Probabilistic Learning | Teaching package published | Twelve beginner-first lessons, three executed notebooks, worked derivations, Bayesian and likelihood utilities, calibration and conformal prediction, assessment, case study and capstone |
| 11 | Advanced Optimisation | Teaching package published | Ten lesson guides, three notebooks, tested utilities, exercises, assessment, original diagrams and optimisation benchmarking capstone |
| 12 | Feature Engineering and Representation Learning | Teaching package published | Ten lesson guides, three notebooks, tested preprocessing and representation utilities, synthetic case study, assessment and capstone; merged through PR #21 |
| 13 | Causal Machine Learning | Teaching package published | Twelve lessons, three notebooks, estimators and diagnostics with tests, synthetic programme case study, assessment and capstone; merged through PR #22 |
| 14 | Neural Network Foundations | Teaching package published | Ten lessons, three notebooks, NumPy MLP and gradient checks, synthetic XOR case study, assessment and capstone; merged through PR #22 |
| 15 | Computer Vision | Teaching package published | Ten lessons, three notebooks, reusable image operations and metrics, worked examples, exercises, case study, assessment and capstone |
| 16 | Sequence Models and Natural Language Processing | Teaching package published | Ten lessons, three notebooks, reusable tokenisation, sequence and attention utilities, retrieval examples, exercises, case study, assessment and capstone |
| 17 | Generative Modelling | Teaching package published | Ten lessons, three executable notebooks, tested autoregressive, VAE, GAN, flow, diffusion and sample-evaluation utilities, worked examples, exercises, synthetic case study, assessment, references and reproducible capstone |
| 18 | Reinforcement Learning | Roadmap outline only | Build agent-environment lessons, simulation labs, policy evaluation and capstone |
| 19 | Graph Machine Learning | Roadmap outline only | Build graph representation lessons, graph-learning labs, datasets and assessment |
| 20 | Multimodal Machine Learning | Roadmap outline only | Build modality-alignment lessons, fusion labs, evaluation and project |
| 21 | Data Engineering for Machine Learning | Roadmap outline only | Build data-pipeline lessons, orchestration labs, quality gates and production project |
| 22 | MLOps and Production Deployment | Roadmap outline only | Build deployment, monitoring, versioning, CI/CD and rollback teaching materials |
| 23 | Model Compression and Inference Optimisation | Roadmap outline only | Build benchmarking, quantisation, serving labs, performance tests and deployment project |
| 24 | Statistical Learning Theory | Roadmap outline only | Build generalisation theory lessons, derivations, simulations and problem sets |
| 25 | Advanced Deep Learning Theory | Roadmap outline only | Build advanced theory lessons, mathematical exercises, paper discussions and research tasks |
| 26 | Probabilistic and Information-Theoretic Learning | Roadmap outline only | Build information theory and probabilistic learning lessons, derivations and labs |
| 27 | Advanced Research Frontiers | Roadmap outline only | Build guided literature reviews, reproducibility exercises and critical research briefs |
| 28 | Research Methodology and Scientific Writing | Roadmap outline only | Build research-design lessons, writing workshops, reproducibility templates and final dissertation-style project |

## Release evidence

**Modules 15 and 16 release evidence:**

- **Merge commit:** `e79de7b793a537fbacd8a639480b1ec2baafac48`
- **Pull request:** [#24: Add Course 2 Modules 15 and 16](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/24)
- **Pull-request CI:** [run 48522536563](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/actions/runs/48522536563) passed unit tests, Ruff, mypy, all six new notebooks, the full course notebook suite, math checks, strict MkDocs and responsive browser tests.


**Modules 13 and 14 release evidence:**

- **Merge commit:** `4af68912fc0631b6e2250e33db45014cebdc7365`
- **Pull request:** [#22: Implement Course 2 Modules 13 and 14](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/22)
- **Pull-request CI:** [run 48494602776](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/actions/runs/48494602776) passed unit tests, Ruff, mypy, all 44 course notebooks, math lint, strict MkDocs build and responsive browser tests.
- **GitHub Pages deployment:** [run 48495937284](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/actions/runs/48495937284) completed successfully for the main-branch merge.

Module 09 was merged to `main` on 7 December 2026, followed by Module 10.

- **Merge commit:** `c43f10c9396959a11a76403463d8a5c46526f40f`
- **Pull request:** [#14: Publish Module 09: Ensemble Learning](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/14)
- **Pull-request CI:** passed unit tests for Modules 00–09, executed all 29 course notebooks and completed a strict MkDocs build.
- **GitHub Pages deployment:** the deployment workflow for the merge commit completed successfully.
- **Post-merge test workflow:** [run 47843098584](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/actions/runs/47843098584) completed successfully.

**Module 10 release evidence:**

- **Merge commit:** `7cca9cb27d73a2e5a4d45c6f0ffe89b966d537e0`
- **Pull request:** [#15: Publish Module 10: Advanced Statistical and Probabilistic Learning](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/15)
- **Pull-request CI:** passed the full unit-test suite, executed all 32 course notebooks and completed `mkdocs build --strict`.
- **Notebook correction:** the conformal-prediction plot initially used invalid negative error-bar lengths; it was changed to interval lines. A missing sort-index assignment was then restored. The final execution passed.

The visual-learning quality pass adds a Mermaid concept map and an accessible SVG chart to each published module lesson page, a consolidated gallery, expanded step-by-step worked walkthroughs and consistent lesson follow-up links. Module 00 also has a dedicated exercises-and-solutions page.

See the [teaching website audit](../teaching-website-audit.md) for the findings and [module development standard](../module-development-standard.md) for the publication checklist.

## Build order

**Module 11 release evidence:**

- **Merge commit:** `93cc0ed607c413bf1d78cffeaa78756fdddaa93c`
- **Pull request:** [#19: Add Module 11: Advanced Optimisation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/pull/19)
- **GitHub Pages deployment:** [run 48287107475](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/actions/runs/48287107475) completed successfully for the merge commit.
- **Main-branch test workflow:** [run 48287107390](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/actions/runs/48287107390) was still running when this status was recorded.

Modules 13 and 14 were published through PR #22. Modules 15 and 16 were published through PR #24. Module 17 adds the next complete Stage 3 teaching package, with its lessons, practical code, notebooks, assessments and responsible-use controls described below. Modules 18–28 remain roadmap outlines until their lessons, labs, solutions, assessments, capstones and automated checks meet the [teaching standard](../module-development-standard.md).


## Modules 15 and 16 release

The published teaching packages are available at [Module 15](../module-15/index.md) and [Module 16](../module-16/index.md). Each includes ten lessons, three executable notebooks, reusable NumPy utilities, automated tests, worked examples, exercises and solutions, a case study, an assessment and a portfolio capstone. All six notebooks executed successfully in CI, alongside the existing course notebooks. Strict MkDocs and responsive browser checks passed.

| 15 | Computer Vision | Teaching package published | Ten lessons, three notebooks, image operations and metrics, case study, assessment and capstone |
| 16 | Sequence Models and Natural Language Processing | Teaching package published | Ten lessons, three notebooks, tokenisation, TF-IDF retrieval, attention and RNN utilities, assessment and capstone |

## Module 17 implementation package

Module 17 adds ten lessons, three CPU-runnable notebooks, tested NumPy utilities for autoregressive modelling, VAE terms, GAN objectives, affine coupling flows and diffusion schedules, sample-distribution metrics, worked examples, exercises and solutions, a synthetic service-demand case study, assessment, references and a reproducible capstone. The required notebooks demonstrate mathematical components and explicitly do not claim to train large end-to-end neural generators. The package deliberately separates tested mathematical components from full neural-model training. Learners must report this boundary when interpreting results.
