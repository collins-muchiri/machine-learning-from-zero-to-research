# Teaching website audit

**Repository:** [machine-learning-from-zero-to-research](https://github.com/collins-muchiri/machine-learning-from-zero-to-research)  
**Reviewed release baseline:** `7cca9cb27d73a2e5a4d45c6f0ffe89b966d537e0`  
**Review date:** 7 December 2026  
**Scope:** Curriculum map, module pages, lessons, examples, exercises, notebooks, datasets, reusable code, tests, navigation and deployment workflow.

## Executive finding

The website has published teaching packages for Modules 00–10 and a complete Module 11 implementation candidate under review. Modules 00–10 have dedicated teaching pages and practical assets. Module 11 has ten lesson guides, practical notebooks, reusable code, tests, worked examples, visual diagrams, assessment and a capstone, but it must remain marked as a candidate until CI, review, merge and deployment succeed. Modules 12–28 remain curriculum outlines and do not yet have equivalent full teaching packages.

## Release update: Module 12 implementation candidate

The Module 11 release is now published. A complete Module 12: Feature Engineering and Representation Learning package is being developed on `feat/module-12-feature-engineering`. It contains ten lesson guides, worked examples, exercises and solutions, a case study, assessment, capstone, references, three synthetic-data notebooks, reusable preprocessing and representation utilities, unit tests and original SVG learning visuals. The candidate is integrated into the branch's MkDocs navigation and CI workflow but remains **In review** and is not included in the published lesson or notebook totals. Its release depends on green tests, notebook execution, strict documentation build, responsive-browser checks, PR review and deployment.

## Evidence by published module

| Module | Lesson count | Teaching materials found | Review note |
|---:|---:|---|---|
| 00 | 8 | Lesson guide, worked examples, quiz and answer key, case study, portfolio assignment, introductory notebooks | Orientation package with applied portfolio evidence |
| 01 | 11 | Lesson guide, worked examples, exercise solutions, case study, assessment, data-quality project, three notebooks and tested utility code | Progression from Python fundamentals to a reusable data-quality tool |
| 02 | 10 | Lesson guide, mathematical examples, exercise solutions, case study, assessment, NumPy project, three notebooks and tested linear-algebra code | Mathematical progression with implementation and verification |
| 03 | 10 | Lesson guide, worked derivations, beginner-first function-family explanations, exercise solutions, case study, assessment, gradient-descent project, three notebooks and tested optimisation code | Theory-to-implementation progression; function families now include motivation, formula structure, identification clues, examples and a visual |
| 04 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, Bayesian capstone, three notebooks, probability utilities and tests | Probability and statistical reasoning with executable practice |
| 05 | 12 | Lesson guide, worked examples, exercise solutions, case study, assessment, data-investigation capstone, three notebooks, synthetic/raw datasets and tested pipeline code | End-to-end data workflow, provenance and reproducibility |
| 06 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, capstone, three notebooks, synthetic datasets and tested model utilities | Regression and classification practice |
| 07 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, three validation/evaluation notebooks, synthetic data generators, split/metric/calibration/bootstrap utilities and tests | Grouped and temporal validation, leakage, metrics, calibration, uncertainty and subgroup robustness |
| 08 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, three clustering/dimensionality/anomaly notebooks, synthetic service profiles and two-moons data, clustering metrics, stability and anomaly utilities | Clustering assumptions, PCA/manifold visualisation, anomaly detection, validation, stability and responsible interpretation |
| 09 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, three ensemble notebooks, synthetic regression data, tested bagging/forest/boosting/stacking utilities, permutation importance and diversity analysis | Bagging, random forests, Extra Trees, boosting, stacking, out-of-fold predictions, error diversity and responsible model selection |
| 10 | 12 | Lesson guide, worked derivations, five step-by-step examples, exercises and solutions, case study, 100-point assessment, forecasting capstone, three executed notebooks, tested likelihood/Bayesian/scoring/conformal utilities and automated documentation checks | Probability estimation, Bayesian updating, predictive uncertainty, calibration and split-conformal intervals |

The eleven published modules (00–10) contain **123 sequenced lessons and 32 notebooks**. Module 11 adds a release candidate with ten lessons and three additional notebooks, not yet included in the published counts. The course also has reusable Python packages and unit tests for its practical modules.

## User interface and learning experience

The refreshed website uses a shared reading stylesheet with a constrained long-form reading column, clearer heading hierarchy, responsive tables and diagrams, consistent chart framing, visible keyboard focus, reduced-motion support and print styling. The homepage and study guide provide a clearer study route. The curriculum navigation separates foundation modules, the published classical-ML sequence, the Module 11 candidate package and roadmap-only outlines. A visual learning gallery offers revision prompts for the published modules.

The interface has not yet been assessed through a formal user study. The next usability review should observe a first-time learner finding the next lesson, locating an answer after attempting an exercise, and reading tables and diagrams on a narrow mobile screen.

## Beginner-first explanation review

The beginner-first review strengthens the published modules beyond topic headings or final-answer examples. Lesson sections include worked examples, practical activities and knowledge checks. Modules 00–03 have additional lesson-level examples to support first exposure to concepts and mathematical notation. Module 03 Lesson 1.2 explains function families through their meaning, motivation, formula structure, recognition clues, numerical examples and an accessible visual. Module 02's opening matrix example is introduced as a labelled data table before showing its shape. Module 09 lessons add worked examples, guided practice and knowledge checks across ensemble-learning methods.

The [Beginner learning guide](beginner-learning-guide.md) explains how to read formulas, identify symbols, distinguish definitions from derivations and modelling assumptions, read Python examples, recognise common function patterns and follow a repeatable lesson routine. The [module development standard](module-development-standard.md) includes explicit beginner-first acceptance criteria. Automated tests check published lesson sections, guide links and the function-family teaching section.

This is a structural and instructional-content check, not a substitute for observing actual new learners. A future usability study should check whether learners can reproduce each worked example and explain the meaning of its result without instructor intervention.

## What works well

- The MkDocs Material site has a home page, curriculum map, learning pathways, search, mathematical rendering, Mermaid diagrams and navigation for published Modules 00–10 plus the Module 11 review candidate.
- The visual-learning quality pass adds a Mermaid concept map and an accessible, labelled SVG chart to every published module lesson page, plus a consolidated [visual learning gallery](visual-learning-gallery.md).
- Published modules have worked-example pages with step-by-step walkthroughs and dedicated exercises or solutions where specified by their module packages.
- Module landing pages explain intended outcomes and study sequence.
- Worked examples and answer keys support independent study.
- Practical notebooks connect mathematical and conceptual material to executable work.
- Case studies and portfolio projects use applied contexts rather than relying only on textbook exercises.
- The Module 09 pull-request workflow passed unit tests for Modules 00–09, executed all 29 notebooks and completed a strict MkDocs build. Module 10's pull-request workflow passed the full unit-test suite, executed all 32 notebooks and completed a strict MkDocs build. The Module 11 implementation candidate is being validated separately; its release status remains under review until its complete workflow and deployment succeed.
- The GitHub Pages deployment workflow for the Module 09 merge commit completed successfully.

## Gaps and risks

### 1. The roadmap is larger than the published teaching site

Modules 12–28 remain outlines in the stage curriculum documents. Module 11 has a complete implementation candidate, but it is not published until its CI and pull-request release gates pass. A list of topics or a lab description is not a teachable module. Each remaining module requires full lesson content, examples, practice with solutions, reproducible data or simulations, assessed work and website navigation.

### 2. Teaching depth should continue to be reviewed

Published lesson guides vary in depth. They include objectives, explanations, practical tasks and knowledge checks, while worked-example pages add numerical and applied walkthroughs. Future reviews should use learner feedback to identify topics that still need longer derivations, more guided code or additional practice.

### 3. The site is content-led, not a hosted coding environment

The website provides documentation and links to executable notebooks. Learners still need to install the documented environment and run notebooks locally or in a compatible notebook service. Browser-based code execution, automatic quiz marking and learner progress tracking are not currently part of the site. These are future enhancements, not capabilities to imply are already available.

### 4. A course map must not be mistaken for course completion

The homepage and curriculum overview must make the distinction between published teaching packages and roadmap-only modules obvious. The [development status page](curriculum/development-status.md) is the source of truth for that distinction.

## Required teaching loop

Every lesson should help a learner move through this cycle:

1. **Understand:** plain-language explanation, terminology, assumptions and mathematical or visual intuition.
2. **See:** a fully worked example with intermediate steps and interpretation.
3. **Try:** a guided calculation, coding task, experiment or structured investigation.
4. **Check:** questions with solutions or explicit feedback criteria.
5. **Apply:** a case study, lab or capstone task that demonstrates transfer beyond the example.

Every module also needs a clear assessment rubric and portfolio-ready evidence. The [module development standard](module-development-standard.md) defines the release requirements.

## Prioritised remediation programme

| Priority | Work | Completion evidence |
|---|---|---|
| 1 | Maintain Modules 00–10 and their working examples, notebooks and tests | Strict docs build, passing tests, all 32 notebooks execute |
| 2 | Pass Module 11 release gates, then complete Modules 12–13: feature engineering and causal machine learning | Green CI, reviewed and merged Module 11 PR, successful Pages deployment, then complete teaching packages for Modules 12 and 13 |
| 3 | Complete Modules 14–20: deep learning and modern model families | Theory-to-code lessons, suitable datasets, practical labs, evaluations and projects |
| 4 | Complete Modules 21–23: engineering and deployment | Reproducible pipelines, APIs, Docker, CI/CD, benchmarking, monitoring and deployment assessments |
| 5 | Complete Modules 24–28: advanced theory and research | Mathematical problem sets, paper-reading guides, reproduction projects and research-writing assessments |
| 6 | Consider browser-based interactive learning | Accessible self-marking checks, code execution sandbox and progress tracking, with privacy and hosting design |

## Verification and limitations

The audit inspected the repository structure, lesson pages, module support documents, MkDocs navigation and GitHub Actions configuration. The Module 09 pull-request validation completed unit tests for Modules 00–09, all 29 notebook executions and a strict MkDocs build. The post-merge test workflow also completed successfully. Module 10 was merged in commit `7cca9cb27d73a2e5a4d45c6f0ffe89b966d537e0`; its pull-request validation passed the full unit-test suite, all 32 notebook executions and a strict MkDocs build. The post-merge GitHub Pages deployment and test workflows are tracked from the latest main-branch commits.

This is a repository and instructional-design audit, not a formal learner usability study. No claim is made that every lesson has been independently taught to a cohort or that the website currently provides interactive browser-based execution.
