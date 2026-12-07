# Curriculum development status

The programme roadmap contains 29 modules. This page distinguishes material that learners can study now from module outlines that still need to be developed into teaching experiences.

## Current release

**Published teaching packages:** Modules 00–09 have dedicated teaching pages, practical notebooks, assessments and applied work. Module 04 has an expanded lesson guide. Modules 07 and 08 now have complete evaluation and unsupervised-learning teaching packages.

**Roadmap outlines only:** Modules 10–28 are curriculum outlines. Their topic lists are planning material, not completed lessons, labs or assessments. They must not be presented as finished course content.

## Module-by-module status

| Module | Topic | Status | Current evidence or next development requirement |
|---:|---|---|---|
| 00 | Introduction to Machine Learning | Teaching package published | Eight lessons, worked examples, quiz and answer key, case study, portfolio assignment and introductory notebooks |
| 01 | Python Programming for Machine Learning | Teaching package published | Eleven lessons, three notebooks, worked examples, exercises and solutions, case study, assessment and tested data-quality project |
| 02 | Linear Algebra for Machine Learning | Teaching package published | Ten lessons, three notebooks, worked examples, exercise solutions, assessment, case study and NumPy project |
| 03 | Calculus and Optimisation Foundations | Teaching package published | Ten lessons, three notebooks, worked examples, exercise solutions, assessment and tested gradient-descent project |
| 04 | Probability and Statistics | Teaching package published | Twelve lessons, worked examples, exercises and solutions, three notebooks, case study, Bayesian capstone, assessment and tested utilities |
| 05 | Data Science and Scientific Computing | Teaching package published | Twelve lessons, three notebooks, synthetic data, worked examples, exercises and solutions, tested data pipeline, case study and capstone |
| 06 | Supervised Learning | Teaching package published | Twelve lessons, three notebooks, synthetic regression and classification datasets, tested model utilities, examples, exercises, assessment and capstone |
| 07 | Model Evaluation and Validation | Teaching package published | Twelve lessons, three executable notebooks, synthetic grouped/time-indexed datasets, split diagnostics, metrics, calibration, bootstrap and subgroup utilities, assessment and capstone |
| 08 | Unsupervised Learning | Teaching package published | Twelve lessons, three executable notebooks, synthetic service-profile and two-moons datasets, clustering/metric/stability utilities, anomaly detectors, assessment and responsible discovery capstone |
| 09 | Ensemble Learning | Teaching package published | Twelve lessons, three executable notebooks, tested bagging/forest/boosting/stacking utilities, permutation importance, diversity analysis, assessment and capstone |
| 10 | Advanced Statistical and Probabilistic Learning | Roadmap outline only | Build probabilistic modelling lessons, uncertainty labs, worked derivations and assessment |
| 11 | Advanced Optimisation | Roadmap outline only | Build numerical optimisation lessons, controlled experiments, diagnostics and project |
| 12 | Feature Engineering and Representation Learning | Roadmap outline only | Build preprocessing lessons, leakage-safe labs, feature-design case study and assessment |
| 13 | Causal Machine Learning | Roadmap outline only | Build causal reasoning lessons, identification exercises, reproducible case study and safeguards |
| 14 | Neural Network Foundations | Roadmap outline only | Build mathematics, backpropagation lessons, implementation labs, exercises and capstone |
| 15 | Computer Vision | Roadmap outline only | Build image-data lessons, vision labs, datasets, evaluation tasks and project |
| 16 | Sequence Models and Natural Language Processing | Roadmap outline only | Build sequence and language lessons, text-processing labs, model comparisons and assessment |
| 17 | Generative Modelling | Roadmap outline only | Build generative-model lessons, sampling experiments, evaluation labs and project |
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

The Module 09 release was checked on 7 December 2026:

- The pull-request validation workflow completed successfully, including unit tests for Modules 00–09, execution of all 29 course notebooks and a strict MkDocs build.
- The GitHub Pages deployment workflow completed successfully for the Module 08 release.
- The Module 09 merge commit will be recorded after the release is merged.

The visual-learning quality pass now adds one Mermaid concept map and one accessible SVG chart to each published module lesson page, a consolidated gallery, expanded step-by-step worked walkthroughs and consistent lesson follow-up links. Module 00 now also has a dedicated exercises-and-solutions page.

See the [teaching website audit](../teaching-website-audit.md) for the findings and [module development standard](../module-development-standard.md) for the publication checklist.

## Build order

Develop the remaining modules in curriculum order unless a prerequisite or portfolio dependency requires otherwise. Module 10 is the next priority after the completed ensemble-learning module. Do not mark a module as published until its lessons, labs, solutions, assessment, capstone and automated checks meet the [teaching standard](../module-development-standard.md).
