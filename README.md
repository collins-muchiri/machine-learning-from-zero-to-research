# Machine Learning Complete: Foundations, Engineering and Research

A free, open, project-led learning programme that takes learners from their first Python and mathematics concepts to advanced machine learning engineering, deep learning, reproducible research and doctoral-level research practice.

**Repository:** [machine-learning-from-zero-to-research](https://github.com/collins-muchiri/machine-learning-from-zero-to-research)  
**Learning website:** [Machine Learning Complete on GitHub Pages](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/).  
**Level:** Beginner to advanced research  
**Approach:** Learn the theory, derive the mathematics, implement the method, evaluate it experimentally, and communicate the evidence.

## What this course is

**Current teaching status:** Modules 00–17 have published teaching packages. Modules 18–28 remain curriculum outlines.

This is a structured curriculum, not a collection of disconnected notebooks. Each stage builds on earlier knowledge and connects mathematical foundations to practical implementations and real-world applications. The published sequence now includes [Module 12: Feature Engineering and Representation Learning](docs/module-12/index.md), [Module 13: Causal Machine Learning](docs/module-13/index.md) and [Module 14: Neural Network Foundations](docs/module-14/index.md).

Learners will work with:
- Python, NumPy, pandas, SciPy and scientific computing
- Probability, statistics, linear algebra and calculus
- Supervised, unsupervised, probabilistic and causal learning
- Neural networks, computer vision, natural language processing and generative models
- Reinforcement learning, graph learning and multimodal systems
- Data engineering, model serving, MLOps, monitoring and inference optimisation
- Statistical learning theory, advanced research methods and scientific writing

The published learning sequence includes [Module 07: Model Evaluation and Validation](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-07/), [Module 08: Unsupervised Learning](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-08/), [Module 09: Ensemble Learning](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-09/), [Module 13: Causal Machine Learning](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-13/), [Module 14: Neural Network Foundations](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-14/), [Module 15: Computer Vision](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-15/) and [Module 16: Sequence Models and Natural Language Processing](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-16/) and [Module 17: Generative Modelling](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/module-17/). The published packages provide complete lessons, notebooks, assessments and capstone projects.

## Curriculum map

| Stage | Modules | Main outcome |
|---|---:|---|
| 0. Orientation | 00 | Understand the field and plan a learning path |
| 1. Programming and mathematics | 01–05 | Build the computational and mathematical foundations |
| 2. Classical machine learning | 06–13 | Train, evaluate and reason about classical models |
| 3. Deep learning | 14–20 | Build modern neural and representation learning systems |
| 4. Engineering and deployment | 21–23 | Deliver reliable, efficient ML systems |
| 5. Advanced theory and research | 24–28 | Read, reproduce, critique and conduct research |

See the [complete curriculum](docs/curriculum/README.md) and [learning roadmap](docs/roadmap.md). The eighteen published teaching packages (Modules 00–17) cover orientation, Python, mathematical foundations, probability and statistics, scientific computing, classical machine learning, causal inference, neural network foundations, computer vision, sequence models, natural language processing and generative modelling. Modules 18–28 remain curriculum outlines.

## How learning works

Every module is designed around a repeatable cycle:

1. **Understand:** Read concept notes and inspect visual explanations.
2. **Derive:** Work through the mathematical reasoning where applicable.
3. **Implement:** Build a transparent baseline, including selected algorithms from scratch.
4. **Experiment:** Change assumptions, parameters and data; record what happens.
5. **Evaluate:** Use appropriate metrics, validation and uncertainty analysis.
6. **Communicate:** Explain findings in a notebook, report or presentation.

The course uses worked examples, guided labs, independent assignments, quizzes, case studies, research reproductions and portfolio projects.

## The continuous capstone

The **ML Research and Engineering Laboratory** runs throughout the programme. Learners progressively build a defensible end-to-end project: problem definition, data documentation, exploratory analysis, baselines, model development, evaluation, error analysis, deployment, monitoring and a final research-style report.

Project datasets must have documented provenance, licensing and permitted use. Never commit private, confidential, personally identifiable or otherwise restricted data.

## Learning pathways

- [Beginner pathway](docs/learning-pathways.md#beginner-pathway)
- [Practitioner pathway](docs/learning-pathways.md#practitioner-pathway)
- [Advanced and research pathway](docs/learning-pathways.md#advanced-and-research-pathway)

## Website and learning experience

The course website is built with MkDocs Material and published using GitHub Actions. Its fluid layout is designed for narrow phones through wide desktop screens, with readable lesson text, horizontally scrollable code and tables, accessible diagrams and responsive navigation. Automated Chromium checks exercise representative pages at phone, tablet, laptop, desktop and wide-screen viewport sizes. Start with the [visual learning gallery](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/visual-learning-gallery/) for revision, or use the [study guide](https://collins-muchiri.github.io/machine-learning-from-zero-to-research/study-guide/) to follow the lesson, example, notebook and exercise sequence.

## Repository structure

```text
.
├── docs/                 # Website landing pages, roadmap and learning guidance
├── curriculum/           # Module outlines and lesson materials
├── mathematics/          # Mathematical reference notes
├── notebooks/            # Executable demonstrations and labs
├── src/                  # Reusable implementation code
├── projects/             # Guided and independent projects
├── diagrams/             # Mermaid and other source diagrams
├── assessments/          # Quizzes, rubrics and practical assessments
├── research/             # Reproduction studies and research practice
├── tests/                # Automated tests
└── .github/workflows/    # Website build and quality checks
```

## Assessment philosophy

Assessment prioritises demonstrated understanding and reproducible work. The proposed programme weighting is:

| Component | Weight |
|---|---:|
| Knowledge checks and quizzes | 10% |
| Mathematical reasoning | 15% |
| Coding laboratories | 25% |
| Applied projects | 20% |
| Research reproduction | 15% |
| Final capstone | 15% |

See [assessment policy](docs/assessment-policy.md).

## Recommended prerequisites

No prior machine learning experience is required. Learners should be willing to practise programming and mathematics consistently. The early modules introduce the required foundations. Advanced modules assume progressively stronger programming, statistical and mathematical skills.

## Core learning resources

The course favours free documentation, open textbooks and openly accessible learning materials. A curated list is maintained in [resources](docs/resources.md). External resources remain subject to their own licences and terms.

## Contributing

Corrections, clearer explanations, accessible diagrams, tested examples and well-documented project ideas are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) before opening a pull request.

## Academic integrity and responsible practice

- Attribute sources, datasets, code and ideas.
- Respect dataset licences, privacy and consent.
- Report negative and inconclusive results.
- Separate training, validation and test data appropriately.
- Do not claim an experiment was run unless it was run.
- Document limitations, uncertainty, compute requirements and environmental costs.
- Treat model outputs as fallible and evaluate foreseeable harms.

## Licence

- **Software source code, tests, reusable code examples and scripts:** MIT License. See [LICENSE](LICENSE).
- **Original course text, diagrams and other non-code learning materials:** Creative Commons Attribution 4.0 International (CC BY 4.0). See [LICENSE-CONTENT.md](LICENSE-CONTENT.md).
- **Third-party works:** books, papers, datasets, packages, images and linked resources retain their own licences and terms. They are not relicensed by this repository.

---
