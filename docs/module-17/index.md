# Module 17: Generative Modelling

> **Teaching status:** Complete teaching package prepared on a feature branch. Publication is subject to CI and review.

## Module at a glance

| Item | Description |
|---|---|
| Curriculum stage | Stage 3: Deep learning and modern model families |
| Prerequisites | Modules 04, 07, 10, 11 and 14–16; probability, likelihood, neural networks and evaluation |
| Duration | Four weeks, approximately 40–48 hours |
| Lessons | 10 |
| Practical notebooks | 3, numbered 49–51 |
| Main tools | Python, NumPy, Matplotlib; optional deep-learning frameworks |
| Capstone | Compare two generative model families on a governed synthetic dataset |

## Why this module matters

A discriminative model estimates a decision or conditional outcome, such as the probability that an example belongs to a class. A generative model instead learns a probability distribution that can describe or produce plausible observations. The distinction matters when the task requires sampling, simulation, uncertainty modelling, data augmentation, content creation or understanding how observations could have arisen.

Generative modelling is not one algorithm. Autoregressive models factorise a joint distribution into ordered conditional probabilities. Variational autoencoders learn a probabilistic latent representation and optimise a lower bound on data likelihood. Generative adversarial networks train a generator against a discriminator. Normalising flows use invertible transformations with exact change-of-variables densities. Diffusion models learn to reverse a gradual noising process.

This module teaches the assumptions and mathematics before optional framework APIs. The reusable package makes key operations inspectable: categorical next-step probabilities, Gaussian latent-variable calculations, stable GAN objectives, an invertible two-dimensional affine coupling layer, diffusion schedules and sample-distribution comparisons.

The core examples use **synthetic data**. They demonstrate mathematical and software behaviour; they do not establish that generated samples are representative, private, accurate, fair or suitable for operational decisions.

## Learning outcomes

By the end of this module, learners should be able to:

1. Distinguish discriminative prediction from generative distribution modelling and identify the target distribution.
2. Factorise a sequence probability with the autoregressive chain rule and explain teacher forcing and sampling.
3. Derive the evidence lower bound (ELBO) for a variational autoencoder and calculate a diagonal-Gaussian Kullback–Leibler divergence.
4. Explain the generator–discriminator game, compare minimax and non-saturating generator objectives, and diagnose mode collapse.
5. Apply the change-of-variables formula and verify an affine coupling transformation by inversion and log-determinant.
6. Derive the forward diffusion marginal from a sequence of Gaussian noising steps and explain reverse denoising.
7. Explain latent spaces, conditional generation and how conditioning information enters a model.
8. Compare temperature, top-k, top-p and classifier-free guidance, including their quality/diversity trade-offs.
9. Select complementary evaluation evidence and explain the limitations of likelihood, visual inspection, Fréchet distance and sample-distribution metrics.
10. Document training-data rights, provenance, memorisation checks, privacy, content risks and human oversight.

## Prerequisite readiness

You should be comfortable with probability distributions, logarithms, expectation, maximum likelihood, matrix operations, neural-network forward passes, gradient-based optimisation and train/validation/test separation. Review Module 04 for probability, Module 07 for evaluation, Module 10 for likelihood and uncertainty, Module 11 for optimisation, Module 14 for neural networks, Module 15 for image representations and Module 16 for autoregressive sequence probability and attention.

## Learning pathway

1. Define what distribution a model is learning and contrast it with a predictive decision rule.
2. Factorise joint sequence probabilities and inspect an autoregressive sampling loop.
3. Introduce latent variables, variational inference and the ELBO.
4. Compare adversarial objectives and inspect generator/discriminator signals.
5. Calculate exact densities through invertible transformations.
6. Build a forward diffusion process and derive its closed-form marginal.
7. Explain latent geometry and conditional information.
8. Control sampling and guidance without confusing confidence with correctness.
9. Evaluate fidelity, diversity, coverage, memorisation and downstream usefulness.
10. Apply governance and provenance controls to generative experiments.

## Visual overview

![An accessible workflow diagram comparing autoregressive, latent-variable, adversarial, flow and diffusion model families, followed by evaluation and data-governance checks.](../assets/learning/module-17-generative-workflow.svg)

**What to notice:** The model families learn or use probability in different ways. Their training objectives and sampling procedures are not interchangeable. Evaluation and governance remain necessary after a model produces plausible-looking output.

## Practical notebooks

| Notebook | Focus | Lessons |
|---|---|---|
| [49: Generative objectives and autoregressive models](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/49_generative_objectives_and_autoregression.ipynb) | Joint versus conditional distributions, categorical likelihood, context counts and reproducible sequence sampling | 1–2 |
| [50: VAEs, GAN objectives and normalising flows](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/50_vae_gan_and_normalising_flows.ipynb) | Reparameterisation, KL divergence, ELBO terms, adversarial losses and an invertible coupling layer | 3–5, 7 |
| [51: Diffusion, sampling and evaluation](https://github.com/collins-muchiri/machine-learning-from-zero-to-research/blob/main/notebooks/51_diffusion_evaluation_and_provenance.ipynb) | Forward noising, reverse-step arithmetic, distribution metrics, sampling controls and provenance review | 6–10 |

All three notebooks run on CPU with NumPy and Matplotlib. They are designed to expose the mathematical building blocks, not to train large image or language generators. Training a modern diffusion or transformer model is an optional extension that requires an appropriate dataset, substantial compute and a separately governed environment.

## Reusable Python package

The tested package in `src/module17` contains:

- Stable categorical negative log-likelihood and GAN loss calculations.
- A smoothed categorical autoregressive model with context back-off and seeded sampling.
- Diagonal-Gaussian log density, KL divergence and reparameterised sampling utilities.
- A two-dimensional affine coupling transformation with exact inverse and log-determinant.
- Linear and cosine variance schedules, forward diffusion sampling and DDPM reverse-step calculations.
- Synthetic mixture data, radial-basis maximum mean discrepancy and sliced Wasserstein distance.

The package is educational and deliberately small. It does not claim to implement or train a complete VAE, GAN, flow stack or diffusion neural network. The distinction between a verified mathematical component and a trained generative system is made explicit throughout the lessons.

## Framework and compute boundary

The required path uses the repository's NumPy and Matplotlib environment. PyTorch or another deep-learning framework is optional and is not installed by the base CI workflow. Optional experiments must record framework and checkpoint versions, hardware, random seeds, data access rights and model licences. Do not download a large pretrained model simply to complete the required lessons.

## Assessment overview

| Component | Weight |
|---|---:|
| Knowledge and mathematical reasoning | 25% |
| Practical implementation and evaluation | 40% |
| Reproducible portfolio capstone | 30% |
| Communication and responsible-use reflection | 5% |
| **Total** | **100%** |

Proposed pass mark: 70%. See [Assessment](assessment.md) for observable criteria and non-compensable errors.

## Module resources

- [Lessons 01–05](lessons-01-05.md) and [Lessons 06–10](lessons-06-10.md)
- [Worked examples](worked-examples.md)
- [Exercises and worked solutions](exercises-solutions.md)
- [Applied case study](case-study.md)
- [Assessment and marking rubric](assessment.md)
- [Generative-model comparison capstone](project.md)
- [References and lesson-to-source map](references.md)

## Completion criteria

Complete all ten lessons, work through the examples, attempt the exercises, execute notebooks 49–51 from clean kernels, verify at least one flow transformation by inversion, reproduce one diffusion forward-noise calculation and compare two synthetic sample sets with a stated metric. Submit the capstone with a baseline, reproducible configuration, data manifest, evaluation evidence, failure analysis and responsible-use plan.

## Continue through the course

[Previous: Module 16, Sequence Models and Natural Language Processing](../module-16/index.md)

[Next: Module 18, Reinforcement Learning](../curriculum/deep-learning.md#module-18-reinforcement-learning)
