# Module 00: Introduction to Machine Learning

> **New to this material?** Start with the [Beginner learning guide](../beginner-learning-guide.md) for help with mathematical notation, formulas, technical vocabulary and code examples.

> **Visual revision:** [Open the course gallery](../visual-learning-gallery.md) for a labelled chart, concept prompt and revision questions linked to this module.


**Stage:** Orientation | **Duration:** 2 weeks | **Level:** Beginner with optional mathematical extensions

## Purpose

Machine learning is not simply selecting an algorithm and pressing Run. A credible project starts with a decision or problem, asks whether learning from data is appropriate, defines measurable success, checks whether the data can support the task, and evaluates results against a meaningful baseline. This module teaches that reasoning before learners study individual algorithms.

## Learning outcomes

By the end of the module, you should be able to:

1. Explain machine learning through the ideas of task, data, model, objective and evaluation.
2. Distinguish AI, machine learning, deep learning and statistical learning.
3. Compare supervised, unsupervised, self-supervised and reinforcement learning.
4. Identify regression, classification, ranking, clustering and generation tasks.
5. Describe an ML lifecycle from problem framing to monitoring.
6. Identify observations, features, targets, labels, training data and test data.
7. Explain generalisation, baselines, overfitting, benchmarks and leakage.
8. Identify privacy, fairness, safety, transparency and accountability risks.
9. Produce a problem-framing dossier with a testable objective and explicit limitations.

## Learning sequence

| Lesson | Focus | Evidence |
|---|---|---|
| 1 | What machine learning is | Explain task, experience and performance |
| 2 | AI, ML, deep learning and statistical learning | Classify examples and explain relationships |
| 3 | Learning paradigms | Select a learning approach for a scenario |
| 4 | Types of ML tasks | Define inputs and outputs |
| 5 | ML lifecycle | Draw the lifecycle and locate feedback loops |
| 6 | Data, features, targets and leakage | Audit a small dataset |
| 7 | Baselines, benchmarks and generalisation | Compare against a simple baseline |
| 8 | Responsible ML | Produce a risk register |

## The complete learning loop

~~~mermaid
flowchart TD
 A[Frame the decision] --> B[Define task and success]
 B --> C[Inspect data and labels]
 C --> D[Establish baseline]
 D --> E[Train and validate]
 E --> F[Evaluate unseen data]
 F --> G{Evidence adequate?}
 G -- No --> C
 G -- Yes --> H[Deploy with safeguards]
 H --> I[Monitor outcomes]
 I --> J[Review, update or retire]
 J --> A
~~~

## Study plan

| Session | Activities | Deliverable |
|---|---|---|
| 1 | Lessons 1–2, concept mapping | Glossary and concept map |
| 2 | Lessons 3–4, task selection | Task-mapping worksheet |
| 3 | Lessons 5–6, lifecycle and data audit | Lifecycle diagram and data dictionary |
| 4 | Lessons 7–8, evaluation and risk discussion | Baseline plan and risk register |
| 5 | Run both notebooks | Reproducible notebook outputs |
| 6 | Case study and peer review | Draft problem-framing dossier |
| 7 | Quiz and portfolio submission | Assessed submission |

## Teaching materials

- [Full lessons 1–8](lessons.md)
- [Python and mathematics worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Case study: forecasting essential supply demand](case-study.md)
- [Quiz, answer key and marking rubric](assessment.md)
- [Portfolio assignment](portfolio.md)
- [Notebook 00: problem framing and regression baseline](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/00_framing_and_regression_baseline.ipynb)
- [Notebook 01: data splits and leakage](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/01_data_splits_and_leakage.ipynb)

## Run the practicals locally

Use Python 3.10 or later. From the repository root:

~~~bash
python -m venv .venv
# Windows PowerShell:
.venv\Scripts\Activate.ps1
# macOS or Linux:
# source .venv/bin/activate
python -m pip install -r requirements-labs.txt
jupyter lab
~~~

Open the notebooks from JupyterLab. The examples use generated synthetic data; no download or sensitive dataset is required.

## Completion standard

You are ready for Module 01 when you can describe the decision before naming an algorithm; identify the unit of analysis, target and prediction time; select a metric that reflects the consequences of error; protect the test set; compare with a baseline; and explain who could be harmed by an incorrect or poorly governed prediction.

**Instructor note:** Use local examples, but do not ask learners to disclose personal or confidential information. Reward sound problem definitions and explicit limitations, not model complexity.


## Next step

Continue to [Module 01: Python Programming for Machine Learning](../module-01/index.md). Review the completion standard above before progressing.

## Continue through the course

<div class="module-path-nav" markdown>

<div markdown>

<span class="path-label">COURSE ROADMAP</span>

[Start with the learning roadmap](../roadmap.md)

</div>

<div markdown>

<span class="path-label">NEXT MODULE</span>

[Module 01: Python Programming for Machine Learning](../module-01/index.md)

</div>

</div>
