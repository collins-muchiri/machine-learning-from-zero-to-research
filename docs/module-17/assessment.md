# Module 17 assessment and marking rubric

## Assessment structure

Total: **100 points**. Proposed pass mark: 70%. Correct calculations without a declared data source, reproducible sampling configuration and evaluation limits are incomplete.

| Component | Points |
|---|---:|
| Knowledge and mathematical reasoning | 25 |
| Practical implementation and evaluation | 40 |
| Reproducible portfolio capstone | 30 |
| Communication and responsible-use reflection | 5 |
| **Total** | **100** |

## Knowledge assessment: 25 points

- **22–25:** Correctly explains distribution targets, autoregressive factorisation, ELBO, adversarial objectives, flow densities, diffusion, sampling and evaluation limitations.
- **18–21:** Strong understanding with minor omissions in derivations, parameter meanings or comparisons.
- **13–17:** Partial understanding; key distinctions between likelihood, sample quality, diversity or coverage remain unclear.
- **0–12:** Confuses model objectives, cannot reproduce core calculations or treats sample plausibility as proof of validity.

The examination should include a chain-rule factorisation, one diagonal-Gaussian KL calculation, a GAN objective comparison, a flow log-determinant and a forward diffusion calculation.

## Practical implementation: 40 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Objective and baseline | 6 | Target distribution and simple baseline clearly defined |
| Autoregressive or latent-variable reasoning | 7 | Correct likelihood/context or ELBO calculations |
| Flow and diffusion operations | 8 | Forward/inverse consistency and correct schedule/noising arithmetic |
| Sampling and reproducibility | 6 | Seeded generation and complete configuration recorded |
| Evaluation and failure review | 8 | Multiple metrics, sample inspection, diversity and coverage checks |
| Tests and provenance | 5 | Edge-case tests, data manifest and rights boundary |
| **Total** | **40** | |

## Capstone: 30 points

| Criterion | Points | Proficient evidence |
|---|---:|---|
| Task and data governance | 5 | Purpose, permitted synthetic or authorised data, and split plan |
| Baseline and model choice | 5 | Architecture justified against a simple baseline |
| Correct implementation | 6 | Objective, sampling and configuration are reproducible |
| Evaluation and failure analysis | 7 | Fidelity, diversity, coverage and failure cases are reviewed |
| Provenance and risk controls | 5 | Rights, privacy, memorisation, release and stop-use checks |
| Reporting | 2 | Conclusions distinguish simulation evidence from real-world claims |
| **Total** | **30** | |

## Communication and reflection: 5 points

- **5:** Clear, traceable report that states assumptions and limitations.
- **3–4:** Understandable report with minor omissions.
- **1–2:** Results or provenance are difficult to reproduce.
- **0:** No meaningful interpretation or evidence.

## Non-compensable errors

A proficient rating is not possible if unapproved personal or confidential data are used; test examples influence model fitting or sampling choices without a separate validation protocol; generated examples are described as observed facts; a single sample or metric is claimed to prove quality or safety; a flow is presented as exact without checking invertibility; or a model release lacks source rights, privacy and human-oversight review.

## Feedback guidance

Identify the learner's main gap: target distribution, likelihood, latent-variable reasoning, adversarial training, invertibility, diffusion arithmetic, sampling controls, distributional evaluation or provenance. Ask for a reproducible calculation or failure example rather than recommending a larger model.
