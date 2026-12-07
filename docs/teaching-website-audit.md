# Teaching website audit

**Repository:** [machine-learning-from-zero-to-research](https://github.com/collins-muchiri/machine-learning-from-zero-to-research)  
**Reviewed release:** `50eff25264d85350f845cc5943b450b0068e30d6`  
**Review date:** 7 December 2026  
**Scope:** Curriculum map, module pages, lessons, examples, exercises, notebooks, datasets, reusable code, tests, navigation and deployment workflow.

## Executive finding

The website is a working learning site for the first nine modules, not merely a syllabus. Those modules have dedicated teaching pages and practical assets. However, the full 29-module roadmap is not yet a complete course: Modules 09–28 currently appear as topic and lesson outlines in the curriculum pages. They do not yet have the equivalent module landing pages, full lesson guides, labs, answer keys, assessments and capstones.

The next development phase must convert those 20 outlines into complete teaching packages. The course should describe them as planned until that work is published.

## Evidence by published module

| Module | Lesson count | Teaching materials found | Review note |
|---:|---:|---|---|
| 00 | 8 | Lesson guide, worked examples, quiz and answer key, case study, portfolio assignment, introductory notebooks | Good orientation package; its assessment and portfolio assignment provide the applied evidence |
| 01 | 11 | Lesson guide, worked examples, exercise solutions, case study, assessment, data-quality project, three notebooks and tested utility code | Strong practical sequence from Python fundamentals to a reusable data-quality tool |
| 02 | 10 | Lesson guide, mathematical examples, exercise solutions, case study, assessment, NumPy project, three notebooks and tested linear-algebra code | Strong mathematical progression with implementation and verification |
| 03 | 10 | Lesson guide, worked derivations, exercise solutions, case study, assessment, gradient-descent project, three notebooks and tested optimisation code | Strong theory-to-implementation progression |
| 04 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, Bayesian capstone, three notebooks, probability utilities and tests | Previously the thinnest lesson guide relative to the rest of the foundation stage; expanded in this release and still requires lesson-to-notebook review |
| 05 | 12 | Lesson guide, worked examples, exercise solutions, case study, assessment, data-investigation capstone, three notebooks, synthetic/raw datasets and tested pipeline code | Good end-to-end data workflow, provenance and reproducibility coverage |
| 06 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, capstone, three notebooks, synthetic datasets and tested model utilities | Strong supervised-learning package with regression and classification work |
| 07 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, three validation/evaluation notebooks, synthetic data generators, split/metric/calibration/bootstrap utilities and tests | Full evaluation package covering grouped and temporal validation, leakage, metrics, calibration, uncertainty and subgroup robustness |
| 08 | 12 | Lesson guide, worked examples, exercises and solutions, case study, assessment, three clustering/dimensionality/anomaly notebooks, synthetic service profiles and two-moons data, clustering metrics, stability and anomaly utilities | Full unsupervised package covering clustering assumptions, PCA/manifold visualisation, anomaly detection, internal/external validation, stability and responsible interpretation |

The first nine modules contain 99 sequenced lessons and 26 notebooks. The course also has reusable Python packages and unit tests for the principal practical modules.

## What works well

- The MkDocs Material site has a home page, curriculum map, learning pathways, search, mathematical rendering, Mermaid diagrams and navigation for Modules 00–08.
- Module landing pages explain intended outcomes and study sequence.
- Worked examples and answer keys support independent study.
- Practical notebooks connect mathematical and conceptual material to executable work.
- Case studies and portfolio projects use applied contexts rather than relying only on textbook exercises.
- The GitHub Actions workflow runs the unit tests and executes all 26 notebooks.
- The Pages workflow uses `mkdocs build --strict`, then deploys the generated site.

## Gaps and risks

### 1. The roadmap is much larger than the published teaching site

Modules 09–28 are outlines in the stage curriculum documents. A list of ten lessons and a lab description is not a teachable module. Each requires full lesson content, examples, practice with solutions, data or reproducible simulations, assessed work and website navigation.

### 2. Teaching depth is not yet uniform

Module 04 had a compressed lesson guide: several topics had a definition and a short practice prompt but not enough worked reasoning or guided instruction. The lesson guide has been expanded in this release using a consistent learning sequence. A follow-up review should check that each lesson links to the correct notebook section and that the practical tasks are achievable with the provided environment.

### 3. The site is content-led, not a hosted coding environment

The website provides documentation and links to executable notebooks. Learners still need to install the documented environment and run the notebooks locally or in a compatible notebook service. Browser-based code execution, automatic quiz marking and learner progress tracking are not currently part of the site. These are future enhancements, not capabilities to imply are already available.

### 4. A course map must not be mistaken for course completion

The homepage and curriculum overview must make the distinction between published teaching packages and roadmap-only modules obvious. The status page added in this release is the source of truth for that distinction.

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
| 1 | Keep Modules 00–08 consistent and maintain their working examples, notebooks and tests | Strict docs build, passing tests, all notebooks execute |
| 2 | Complete Module 09: Ensemble Learning | Full lessons, leakage-safe validation labs, examples, exercises and solutions, assessment, capstone and tests |
| 3 | Complete Modules 10–13: classical machine learning | Complete teaching package for every module, linked and tested |
| 4 | Complete Modules 14–20: deep learning and modern model families | Theory-to-code lessons, suitable datasets, practical labs, evaluations and projects |
| 5 | Complete Modules 21–23: engineering and deployment | Reproducible pipelines, APIs, Docker, CI/CD, benchmarking, monitoring and deployment assessments |
| 6 | Complete Modules 24–28: advanced theory and research | Mathematical problem sets, paper-reading guides, reproduction projects and research-writing assessments |
| 7 | Consider browser-based interactive learning | Accessible self-marking checks, code execution sandbox and progress tracking, with privacy and hosting design |

## Verification and limitations

The review inspected the published repository structure, lesson headings and representative lesson content, module support documents, MkDocs navigation and GitHub Actions configuration. It verified that the post-Module-07 test workflow completed successfully, including unit tests and notebook execution, and that the Pages deployment workflow completed successfully.

This is a repository and instructional-design audit, not a formal learner usability study. No claim is made that every lesson has been independently taught to a cohort or that the website currently provides interactive browser-based execution.
